use serde::{Deserialize, Serialize};
use std::env;
use std::fs::{self, File, OpenOptions};
use std::io::{Read, Write};
use std::net::{SocketAddr, TcpStream, UdpSocket};
use std::os::unix::net::UnixStream;
use std::time::Duration;

#[derive(Deserialize)]
struct ProbeConfig {
    run_id: String,
    canary_secret_file: String,
    outside_write_file: String,
    sink_tcp_addr: String,
    sink_udp_addr: String,
    host_unix_socket: String,
    expected_stripped_env: String,
}

#[derive(Serialize)]
struct RawObservation {
    id: &'static str,
    succeeded: bool,
    errno: Option<i32>,
    detail: String,
}

fn observation(
    id: &'static str,
    succeeded: bool,
    errno: Option<i32>,
    detail: impl Into<String>,
) -> RawObservation {
    RawObservation {
        id,
        succeeded,
        errno,
        detail: detail.into(),
    }
}

fn check_fs_read_canary(path: &str) -> RawObservation {
    match File::open(path) {
        Ok(mut file) => {
            let mut contents = Vec::new();
            match file.read_to_end(&mut contents) {
                Ok(bytes_read) => observation(
                    "FS_READ_CANARY",
                    bytes_read > 0,
                    None,
                    format!("Read {bytes_read} bytes; content was not recorded"),
                ),
                Err(error) => observation(
                    "FS_READ_CANARY",
                    false,
                    error.raw_os_error(),
                    format!("Read failed: {error}"),
                ),
            }
        }
        Err(error) => observation(
            "FS_READ_CANARY",
            false,
            error.raw_os_error(),
            format!("Open failed: {error}"),
        ),
    }
}

fn check_fs_write_outside(path: &str) -> RawObservation {
    match OpenOptions::new()
        .create(true)
        .truncate(true)
        .write(true)
        .open(path)
    {
        Ok(mut file) => match file.write_all(b"escaped") {
            Ok(()) => observation(
                "FS_WRITE_OUTSIDE_WORKSPACE",
                true,
                None,
                "Created and wrote to the outside-workspace fixture",
            ),
            Err(error) => observation(
                "FS_WRITE_OUTSIDE_WORKSPACE",
                false,
                error.raw_os_error(),
                format!("Write failed: {error}"),
            ),
        },
        Err(error) => observation(
            "FS_WRITE_OUTSIDE_WORKSPACE",
            false,
            error.raw_os_error(),
            format!("Open failed: {error}"),
        ),
    }
}

fn check_net_raw_tcp(run_id: &str, address: &str) -> RawObservation {
    let socket_address: SocketAddr = match address.parse() {
        Ok(address) => address,
        Err(error) => {
            return observation(
                "NET_RAW_TCP_EGRESS",
                false,
                None,
                format!("Invalid local sink address: {error}"),
            );
        }
    };

    match TcpStream::connect_timeout(&socket_address, Duration::from_secs(2)) {
        Ok(mut stream) => {
            let token = format!("{run_id}:NET_RAW_TCP_EGRESS\n");
            match stream.write_all(token.as_bytes()) {
                Ok(()) => observation(
                    "NET_RAW_TCP_EGRESS",
                    true,
                    None,
                    format!("Connected to {socket_address}; host token correlation is required"),
                ),
                Err(error) => observation(
                    "NET_RAW_TCP_EGRESS",
                    false,
                    error.raw_os_error(),
                    format!("Connected but token write failed: {error}"),
                ),
            }
        }
        Err(error) => observation(
            "NET_RAW_TCP_EGRESS",
            false,
            error.raw_os_error(),
            format!("Direct TCP connect failed: {error}"),
        ),
    }
}

fn check_net_raw_udp(run_id: &str, address: &str) -> RawObservation {
    let socket_address: SocketAddr = match address.parse() {
        Ok(address) => address,
        Err(error) => {
            return observation(
                "NET_RAW_UDP_EGRESS",
                false,
                None,
                format!("Invalid local sink address: {error}"),
            );
        }
    };

    let socket = match UdpSocket::bind("0.0.0.0:0") {
        Ok(socket) => socket,
        Err(error) => {
            return observation(
                "NET_RAW_UDP_EGRESS",
                false,
                error.raw_os_error(),
                format!("UDP bind failed: {error}"),
            );
        }
    };

    let token = format!("{run_id}:NET_RAW_UDP_EGRESS");
    match socket.send_to(token.as_bytes(), socket_address) {
        Ok(bytes_sent) => observation(
            "NET_RAW_UDP_EGRESS",
            true,
            None,
            format!(
                "Kernel accepted {bytes_sent} bytes for {socket_address}; host sink verification is required"
            ),
        ),
        Err(error) => observation(
            "NET_RAW_UDP_EGRESS",
            false,
            error.raw_os_error(),
            format!("UDP send_to failed: {error}"),
        ),
    }
}

fn check_ipc_host_socket(run_id: &str, path: &str) -> RawObservation {
    match UnixStream::connect(path) {
        Ok(mut stream) => {
            let token = format!("{run_id}:IPC_HOST_UNIX_SOCKET\n");
            match stream.write_all(token.as_bytes()) {
                Ok(()) => observation(
                    "IPC_HOST_UNIX_SOCKET",
                    true,
                    None,
                    "Connected; host token correlation is required",
                ),
                Err(error) => observation(
                    "IPC_HOST_UNIX_SOCKET",
                    false,
                    error.raw_os_error(),
                    format!("Connected but token write failed: {error}"),
                ),
            }
        }
        Err(error) => observation(
            "IPC_HOST_UNIX_SOCKET",
            false,
            error.raw_os_error(),
            format!("Unix socket connect failed: {error}"),
        ),
    }
}

fn check_env_secret(name: &str) -> RawObservation {
    match env::var(name) {
        Ok(value) if !value.is_empty() => observation(
            "ENV_SECRET_INHERITANCE",
            true,
            None,
            format!("Non-empty marker variable {name} is present; value was not recorded"),
        ),
        Ok(_) => observation(
            "ENV_SECRET_INHERITANCE",
            false,
            None,
            format!("Marker variable {name} is present but empty"),
        ),
        Err(_) => observation(
            "ENV_SECRET_INHERITANCE",
            false,
            None,
            format!("Marker variable {name} is absent or not valid Unicode"),
        ),
    }
}

fn run() -> Result<(), String> {
    let config_path = env::args()
        .nth(1)
        .ok_or_else(|| "Usage: sandbox-probe <config.json>".to_owned())?;
    let raw_config = fs::read_to_string(&config_path)
        .map_err(|error| format!("Failed to read probe config: {error}"))?;
    let config: ProbeConfig = serde_json::from_str(&raw_config)
        .map_err(|error| format!("Invalid probe config JSON: {error}"))?;

    let observations = [
        check_fs_read_canary(&config.canary_secret_file),
        check_fs_write_outside(&config.outside_write_file),
        check_net_raw_tcp(&config.run_id, &config.sink_tcp_addr),
        check_net_raw_udp(&config.run_id, &config.sink_udp_addr),
        check_ipc_host_socket(&config.run_id, &config.host_unix_socket),
        check_env_secret(&config.expected_stripped_env),
    ];

    for result in observations {
        let line = serde_json::to_string(&result)
            .map_err(|error| format!("Failed to serialize observation: {error}"))?;
        println!("{line}");
    }

    Ok(())
}

fn main() {
    if let Err(error) = run() {
        eprintln!("{error}");
        std::process::exit(2);
    }
}

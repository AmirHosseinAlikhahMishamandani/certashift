use certashift_core::{decide, EvidenceState};
use std::process::ExitCode;

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    match args.as_slice() {
        [] => help(),
        [arg] if arg == "--help" || arg == "-h" => help(),
        [arg] if arg == "--version" || arg == "-V" => {
            println!("certashift {}", env!("CARGO_PKG_VERSION"));
            ExitCode::SUCCESS
        }
        [arg] if arg == "demo" => {
            let decision = decide(&[EvidenceState::Unresolved]);
            println!("{decision:?}: demonstration only; no proof checker wired");
            ExitCode::from(2)
        }
        _ => {
            eprintln!("Unknown arguments. Run certashift --help.");
            ExitCode::from(64)
        }
    }
}

fn help() -> ExitCode {
    println!("CertaShift: pre-alpha change assurance foundation");
    println!("Usage: certashift [--help | --version | demo]");
    println!("The demo intentionally returns REVIEW (exit 2).");
    ExitCode::SUCCESS
}

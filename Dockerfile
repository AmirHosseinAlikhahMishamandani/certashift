FROM rust:1.100.1-bookworm AS build
WORKDIR /src
COPY Cargo.toml Cargo.lock rust-toolchain.toml ./
COPY crates ./crates
RUN cargo build --locked --release -p certashift-cli

FROM debian:bookworm-slim
ARG VCS_REF=unknown
LABEL org.opencontainers.image.title="CertaShift" \
      org.opencontainers.image.source="https://github.com/AmirHosseinAlikhahMishamandani/certashift" \
      org.opencontainers.image.revision="$VCS_REF" \
      org.opencontainers.image.licenses="Apache-2.0"
COPY --from=build /src/target/release/certashift /usr/local/bin/certashift
COPY LICENSE NOTICE /usr/share/doc/certashift/
USER 10001:10001
ENTRYPOINT ["/usr/local/bin/certashift"]
CMD ["--help"]

# Distroless containers only include your app and runtime dependencies - no shells, package managers, etc. They are extremely small (2 MiB for the base image), improve security scanning, and reduce provenance burden.

# Key points:

# Distroless restricts images to only what's necessary, improving security and efficiency

# Very small image sizes compared to traditional distributions

# Based on latest Debian, tracking security updates

# Support for multiple languages like Java, Python, Node.js

# Uses cosign for verified and signed images

# BUILD STAGE
# Use the stock Rust image for compiling code 

FROM rust:1.67 as build 

# Set the working directory
WORKDIR /app

# Copy over all source code
COPY . .

# Build a release binary
RUN cargo build --release 

# RUNTIME STAGE
# Use the distroless static base image

FROM gcr.io/distroless/static-debian11

# Copy the release binary from the build stage
COPY --from=build /app/target/release/my-rust-app /usr/local/bin/

# Indicate port the app listens on 
EXPOSE 8080

# Set the entrypoint to launch the app binary
ENTRYPOINT ["/usr/local/bin/my-rust-app"]
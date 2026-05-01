# Dockerfile for container-b (sidecar)
# This container provides a directory with initial files for container-a to read and write

FROM alpine:latest

# Create the shared directory
RUN mkdir -p /opt/kana/desktop

# Create initial files in the shared directory
RUN cat > /opt/kana/desktop/README.md << 'EOF'
# Shared Directory

This directory is shared between container-a and container-b.

## Files
- **config.json** - Sample configuration file
- **data.txt** - Sample data file
- **log.txt** - Log file (created and updated by container-a)

## Usage
Container-a can read from and write to any files in this directory.
EOF

RUN cat > /opt/kana/desktop/config.json << 'EOF'
{
  "app_name": "testbench",
  "version": "1.0",
  "shared_volume": "/opt/kana/desktop",
  "initialized_by": "container-b",
  "timestamp": "2026-05-01"
}
EOF

RUN cat > /opt/kana/desktop/data.txt << 'EOF'
Sample Data File
================

This file contains initial sample data provided by container-b.

Line 1: Initial data
Line 2: Container-a can append to this file
Line 3: Modifications are persistent during pod lifetime
EOF

# Create an empty log file for container-a to write to
RUN touch /opt/kana/desktop/log.txt && chmod 666 /opt/kana/desktop/log.txt

# Keep the container running - don't exit
CMD ["sh", "-c", "echo 'Container-b: Shared directory initialized at /opt/kana/desktop' && tail -f /dev/null"]

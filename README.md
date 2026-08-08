# Homelab SmartCheck Dashboard

## Overview

A lightweight Flask dashboard for monitoring SMART disk health and statistics.

The dashboard displays:
* Drive temperature
* Power-on hours
* SSD health
* Power cycle count
* Historical SMART data
* Recent readings

SMART data is provided by the [Homelab SmartCheck API](https://github.com/Pica-Eduard-Ionut/Smartcheck-API).

## Project Structure

```text
.
├── api/
├── dashboard/
├── compose.yaml
├── setup.sh
├── LICENSE
└── README.md
```

* `api/` - Homelab SmartCheck API (that is created when executing `setup.sh`).
* `dashboard/` - Flask dashboard application.
* `compose.yaml` - Runs both containers.
* `setup.sh` - Clones the SmartCheck API repository.

## Setup

Run the setup script:

```bash
./setup.sh
```

If required:

```bash
chmod +x setup.sh
```

The setup script clones the SmartCheck API repository into `api/`.

## Run

Build and start the application:

```bash
podman compose up -d -- build
```

The dashboard is available at:

```text
http://<server>:6050
```

Stop the application:

```bash
podman compose down
```

View logs:

```bash
podman compose logs -f
```

## Ports

| Service        |   Port |
| -------------- | -----: |
| Dashboard      | `6050` |
| SmartCheck API | `8000` |

The dashboard communicates with the API internally through the Compose network.

## SMART History

The dashboard supports:

* Last 7 available logs
* Last 30 available logs

The selected range is requested from the API using the `limit` parameter. The dashboard displays however many logs are actually available.

## License

See the [LICENSE](LICENSE) file for details.

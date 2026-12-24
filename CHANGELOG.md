# Changelog

## 0.1.8

- `StatusInfo.network_download_speed` and `network_upload_speed` say `"not installed"` when the speedtest command is not found. They gave `None`.
- `StatusInfoReader` stops as soon as it is closed, not at the end of the interval between two readings, so opening it again does not wait for that either.
- At most 10,000 readings wait to be read. When nobody reads, the oldest are dropped; before, they piled up without limit.
- `SyncQueue`, the queue the reader used inside, is gone.

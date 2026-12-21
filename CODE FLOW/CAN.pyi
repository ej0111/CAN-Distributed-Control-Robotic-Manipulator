"""Editor support for ESP32-WROOM-32U MicroPython CAN R3. Keep on the Mac."""
from typing import ClassVar, Final, Literal, TypedDict

BUILD: Final[Literal["wroom32u_can_r3"]] = "wroom32u_can_r3"
_TxStatus = Literal["idle", "pending", "acked", "failed", "bus_off", "cancelled", "timeout"]

class _BaseInfo(TypedDict):
    initialized: bool

class _Info(_BaseInfo, total=False):
    state: int
    msgs_to_tx: int
    msgs_to_rx: int
    tx_error_counter: int
    rx_error_counter: int
    tx_failed_count: int
    rx_missed_count: int
    rx_overrun_count: int
    arb_lost_count: int
    bus_error_count: int

class CAN:
    """One shared TWAI controller. Construct once for all four joints."""
    NORMAL: ClassVar[int]
    LISTEN_ONLY: ClassVar[int]
    RUNNING: ClassVar[int]
    STOPPED: ClassVar[int]
    BUS_OFF: ClassVar[int]
    RECOVERING: ClassVar[int]

    def __init__(self, bus: Literal[0] = 0, *, mode: int = NORMAL,
                 tx: int = 21, rx: int = 22, bitrate: Literal[500000] = 500000,
                 extframe: Literal[False] = False, tx_queue: int = 4,
                 rx_queue: int = 16) -> None:
        """Bus 0 at 500 kbit/s. NORMAL or LISTEN_ONLY. TX queue 1–32, RX queue 1–64."""
        ...
    def send(self, data: bytes | bytearray | memoryview | list[int] | tuple[int, ...],
             id: int, *, timeout: int = 100) -> None:
        """Send up to 8 bytes to ID 0–0x7FF. Timeout in ms (0–10000).
        Zero starts one asynchronous send. Poll tx_status() before sending again.
        A hardware ACK does not confirm an application reply.
        """
        ...
    def recv(self, *, timeout: int = 1000) -> tuple[int, bool, bool, bytes]:
        """Return (identifier, extended, remote, payload). Timeout 0–10000 ms.
        Zero polls once. An empty read raises OSError.
        """
        ...
    def any(self) -> bool:
        """True when at least one received frame is queued."""
        ...
    def info(self) -> _Info:
        """Read queue and error counters. Only initialized is present after deinit."""
        ...
    def state(self) -> int:
        """Compare with CAN.RUNNING, CAN.STOPPED, CAN.BUS_OFF or CAN.RECOVERING."""
        ...
    def tx_status(self) -> _TxStatus:
        """Poll the last transmission and collect any completed result."""
        ...
    def cancel_tx(self) -> _TxStatus:
        """Stop a pending transmission. A frame may already have reached the bus."""
        ...
    def recover(self) -> bool:
        """Return True when running. Retry later if False. Restart clears the RX queue."""
        ...
    def deinit(self) -> None:
        """Release the TWAI interface."""
        ...

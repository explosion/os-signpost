from typing import Optional

try:
    from typing import Protocol
except ImportError:  # Python 3.6 and 3.7
    from typing_extensions import Protocol


class EndInterval(Protocol):
    """Callback returned by Signposter.begin_interval."""

    def __call__(
        self, end_msg: Optional[str] = None, public: bool = False
    ) -> None:
        ...

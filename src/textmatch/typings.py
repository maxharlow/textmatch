from typing import Protocol, Callable, TypeAlias, TypedDict, Optional
import polars
import pyarrow # transitive dependency of polars
import pandas # transitive dependency of polars
import dedupe._typing

PolarsDataframe: TypeAlias = polars.DataFrame
ArrowDataframe: TypeAlias = pyarrow.Table
PandasDataframe: TypeAlias = pandas.DataFrame

DedupeLabelledData: TypeAlias = dedupe._typing.TrainingData

class MatchField(TypedDict('MatchFieldRequired', {'1': str, '2': str}), total=False):
    method: str

class Matchblock(TypedDict, total=False):
    fields: list[MatchField]
    method: str
    combiner: str
    ignores: list[str]
    threshold: float

Source: TypeAlias = dict[str, str] | PolarsDataframe | ArrowDataframe | PandasDataframe
Matching: TypeAlias = list[Matchblock]
Blocks: TypeAlias = list[tuple[int, list[tuple[str, str]], list[tuple[str, str]], list[Optional[str]], list[str], str, str, float]]
Ticker: TypeAlias = Callable[[int], Optional[Callable[[], None]]]
Progress: TypeAlias = Callable[[str, int], Callable[[], None]]

class Alert(Protocol):
    def __call__(self, message: str, *, importance: Optional[str] = None) -> None: ...

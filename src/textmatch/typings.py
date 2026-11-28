from typing import Protocol, Callable, TypedDict, Optional
import polars
import pyarrow # transitive dependency of polars
import pandas # transitive dependency of polars
import dedupe._typing

type PolarsDataframe = polars.DataFrame
type ArrowDataframe = pyarrow.Table
type PandasDataframe = pandas.DataFrame

type DedupeLabelledData = dedupe._typing.TrainingData

class MatchField(TypedDict('MatchFieldRequired', {'1': str, '2': str}), total=False):
    method: str

class Matchblock(TypedDict, total=False):
    fields: list[MatchField]
    method: str
    combiner: str
    ignores: list[str]
    threshold: float

type Source = dict[str, str] | PolarsDataframe | ArrowDataframe | PandasDataframe
type Matching = list[Matchblock]
type Blocks = list[tuple[int, list[tuple[str, str]], list[tuple[str, str]], list[Optional[str]], list[str], str, str, float]]
type Ticker = Callable[[int], Optional[Callable[[], None]]]
type Progress = Callable[[str, int], Callable[[], None]]

class Alert(Protocol):
    def __call__(self, message: str, *, importance: Optional[str] = None) -> None: ...

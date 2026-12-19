from abc import ABC, abstractmethod
from typing import Self

import plotly.graph_objects as go
import polars as pl
from pypalettes import load_palette


class Tims(ABC):
    def __init__(
        self,
        data: pl.DataFrame,
        name: str,
        period_var: str,
        group_var: str,
        marker_var: str | None,
        line_var: str | None,
        text_var: str | None,
        textpos_var: str | None,
    ) -> None:
        self.data = data
        self.name = name
        self.period_var = period_var
        self.group_var = group_var
        self.marker_var = marker_var
        self.line_var = line_var
        self.text_var = text_var
        self.textpos_var = textpos_var
        self.set_palette()
        self.set_line()
        self.set_marker()
        self.set_textfont()
        self.fig = go.Figure()

    def titles(self, title: str, subtitle: str | None = None) -> Self:
        self.fig.update_layout(
            title={"text": title, "subtitle": {"text": subtitle}},
        )
        return self

    def template(self, templ: go.layout.Template) -> Self:
        self.fig.update_layout(template=templ)
        return self

    def set_palette(self, name: str = "Classic_10") -> Self:
        self.palette = load_palette(name)
        return self

    def set_line(self, size: int = 3, shape: str = "solid") -> Self:
        self.geom_line = {"size": size, "shape": shape}
        return self

    def set_marker(self, size: int = 10, shape="circle") -> Self:
        # Options: 'circle', 'diamond', 'cross', 'x' ...
        self.geom_marker = {"size": size, "shape": shape}
        return self

    def set_textfont(self, size: int = 12, color="navy") -> Self:
        self.geom_textfont = {"size": size, "color": color}
        return self

    def execute(self) -> Self:
        self.create_base()
        return self

    @abstractmethod
    def create_base(self) -> Self:
        pass

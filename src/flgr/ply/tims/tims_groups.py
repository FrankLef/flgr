import itertools
from typing import Self

import plotly.graph_objects as go
import polars as pl

from .base import Tims


class PlyTimsGroups(Tims):
    def create_base(self) -> Self:
        data = self.data
        group_var = self.group_var
        period_var = self.period_var

        groups = data[group_var].unique(maintain_order=True).to_list()
        color_cycle = itertools.cycle(self.palette)
        fig = go.Figure()
        for group in groups:
            df = data.filter(pl.col(group_var).eq(group))
            # NOTE: not required anymore with plotly>=7.0
            # a_color = convert_hex_to_rgba(next(color_cycle))
            a_color = next(color_cycle)
            if self.marker_var:
                fig.add_trace(
                    go.Scatter(
                        x=df[period_var],
                        y=df[self.marker_var],
                        mode="markers",
                        marker={
                            "color": a_color,
                            "size": self.geom_marker["size"],
                            "symbol": self.geom_marker["shape"],
                        },
                        name=group,
                        showlegend=False,
                    )
                )
            if self.line_var:
                fig.add_trace(
                    go.Scatter(
                        x=df[period_var],
                        y=df[self.line_var],
                        mode="lines",
                        line={
                            "color": a_color,
                            "width": self.geom_line["size"],
                            "dash": self.geom_line["shape"],
                        },
                        name=group,
                        # showlegend=True, let global settings decide
                    )
                )
            if self.text_var:
                if not self.textpos_var:
                    msg = f"`textpos_var` cannot be empty when `textvar` ('{self.text_var}') is given."
                    raise ValueError(msg)
                fig.add_trace(
                    go.Scatter(
                        x=df[period_var],
                        y=df[str(self.textpos_var)],
                        mode="text",
                        text="<i>" + df[self.text_var] + "</i>",
                        textposition="top right",
                        textfont_size=self.geom_textfont["size"],
                        textfont={"color": self.geom_textfont["color"]},
                        name=group,
                        showlegend=False,
                    )
                )
        fig.update_layout(template="none")
        self.fig = fig
        return self

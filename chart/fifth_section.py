import pandas as pd 
import numpy as np
import plotly.graph_objects as go 

class FifthSection : 
    def __init__(self,df) : 
        self.df = df
        self.colors_promo = {
            'Flash Sale'       : '#F87171',
            'Bundle'           : '#F59E0B',
            'Regular'          : '#34D399',
            'Loyalty Discount' : '#22D3EE',
            'No Promo'         : '#60A5FA',
            }
        self.quarter_order = ['Q1', 'Q2', 'Q3', 'Q4']
        self.pivot_qp = (self.df.groupby(['quarter_label', 'promo_type'])['revenue']
                    .sum()
                    .unstack(fill_value=0)
                    /1_000_000
                    )
        self.pivot_qp = self.pivot_qp.reindex(self.quarter_order)

    def promo_quarter_composition (self) : 
        fig = go.Figure()
        for promo in self.pivot_qp.columns : 
            fig.add_trace(
                go.Bar(
                    x=self.pivot_qp.index,
                    y=self.pivot_qp[promo],
                    name=promo,
                    marker=dict(
                        color=self.colors_promo.get(promo, '#94A3B8')
                    ),
                    text=[
                        f'{v:.0f}M'
                        if v > self.pivot_qp.values.max()*0.04
                        else ''
                        for v in self.pivot_qp[promo]
                    ],
                    textposition='inside'
                )
            )
        total_per_q = self.pivot_qp.sum(axis=1)
        fig.add_trace(
            go.Scatter(
                x=total_per_q.index,
                y=total_per_q.values,
                mode='text',
                text=[
                    f'{v:.0f}M'
                    for v in total_per_q.values
                ],
                textposition='top center',
                showlegend=False
            )
        )
        fig.update_layout(
            title='Quarterly Revenue & Promo Composition',
            barmode='stack',
            xaxis_title='Quarter',
            yaxis_title='Revenue (Rp ... M)',
            height=500,
            hovermode='x unified'
            )
        return fig 
    
    def quarter_promo_proportion (self) : 
        pivot_pct = self.pivot_qp.div(self.pivot_qp.sum(axis=1), axis=0) * 100
        x = np.arange(len(self.pivot_qp.index))
        bottom_pct = np.zeros(len(pivot_pct))
        fig = go.Figure()
        for promo in pivot_pct.columns :
            fig.add_trace(
                go.Bar(
                    x=pivot_pct.index,
                    y=pivot_pct[promo].values,
                    name=promo,
                    marker=dict(
                        color=self.colors_promo.get(promo, '#94A3B8')
                    ),
                    text=[
                        f'{v:.0f}%'
                        if v > 4
                        else ''
                        for v in pivot_pct[promo]
                    ],
                    textposition='inside'
                )
            )
        fig.update_layout(
            title='Proportion of Promo per Quarter (%)',
            barmode='stack',
            height=500,
            hovermode='x unified',
            yaxis=dict(
                title='Percentage (%)',
                range=[0, 100]
                ),
            xaxis=dict(
                title='Quarter'
                )
        )
        return fig
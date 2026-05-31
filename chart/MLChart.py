import pandas as pd 
import numpy as np 
import plotly.graph_objects as go 

from sklearn.metrics import roc_curve

class MLChart : 
    def __init__ (self, df) : 
        self.df = df 
        self.colors_segment = {
            'High Value'     : '#00C6A8',
            'Mid Tier 2'     : '#009BE5',
            'Shopper Budget' : '#0072FF'
        }
    def feature_importance (self, X, rf) : 
        feature_names = X if isinstance(X, list) else X.columns
        fi = pd.DataFrame({'Feature' : feature_names, 'Importance' : rf.feature_importances_}).sort_values('Importance', ascending=True).tail(12)
        bar_colors = ['#2EF2C9' if v > fi['Importance'].quantile(0.75)
               else '#38BDF8' if v > fi['Importance'].median()
               else '#1E3A5F' for v in fi['Importance']]
        fig = go.Figure()
        fig.add_trace(
            go.Bar(
                x=fi['Importance'],
                y=fi['Feature'],
                orientation='h',
                marker=dict(
                    color=bar_colors
                )
            )
        )
        fig.update_layout(
            title= "Feature Importance",
            xaxis_title= "Importance",
            yaxis_title="Feature"
        )
        return fig
    def ROC_curve (self, y_test, y_prob, auc) : 
        fpr, tpr, _ = roc_curve(y_test,y_prob)
        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=fpr,
                y=tpr,
                mode='lines',
                line=dict(
                    width=3,
                    color='#22D3EE'
                ),
                name=f'ROC Curve (AUC : {auc:.3f})'
            )
        )
        fig.add_trace(
             go.Scatter(
                x=[0,1],
                y=[0,1],
                mode='lines',
                name='Random',
                line=dict(
                    dash='dash',
                    color='#64748B'
                )
            )
        )
        fig.update_layout(
            title= "ROC Curve - Return Risk Detection",
            xaxis_title= "False Positive Rate",
            yaxis_title= "True Positive Rate"
        )
        return fig
    
    def scatter_revenue_margin (self, df_cluster) : 
        fig = go.Figure()
        for seg, grp in df_cluster.groupby('segment') : 
            fig.add_trace(
                go.Scatter(
                    x=grp['revenue'],
                    y=grp['margin_pct'],
                    mode='markers',
                    name=seg,
                    opacity=0.8,
                    marker=dict(
                        color=self.colors_segment.get(seg, '#94A3B8'),
                        size=6
                    ),
                    hovertemplate=
                    '<b>Segment:</b> ' + seg + '<br>' +
                    '<b>Revenue:</b> Rp %{x:,.0f}<br>' +
                    '<b>Margin:</b> %{y:.1f}%<br>' +
                    '<extra></extra>'
                )
            )
        fig.update_xaxes(
            type='log'
        )
        fig.update_layout(
            title="Revenue Vs Margin Scatter Plot",
            xaxis_title="Revenue (Rp)",
            yaxis_title="Margin (%)"
        )
        return fig
    
    def segment_distribution (self, df_cluster) : 
        seg_dist = df_cluster['segment'].value_counts()
        bar_colors = [self.colors_segment.get(seg, '#94A3B8') for seg in seg_dist.index]
        fig = go.Figure()
        fig.add_trace(
            go.Bar(
                x=seg_dist.index,
                y=seg_dist.values,
                marker=dict(color=bar_colors),
                text=[
                    f'{v}<br>({v/len(df_cluster)*100:.0f}%)'
                    for v in seg_dist.values
                      ],
                textposition='outside'
            )
        )
        fig.update_layout(
            title='Distribution per Segment',
            xaxis_title='Segment',
            yaxis_title='Total Transactions'
        )
        return fig
    
    def radar_segment_profile (self, profil, cluster_name) :
        profil_norm = profil[
            [
            'Revenue_mean',
            'Margin_mean',
            'Qty_mean',
            'Discount_mean',
            'Rating_mean'
            ]
        ]
        profil_norm = (profil_norm - profil_norm.min())/(profil_norm.max() - profil_norm.min() + 1e-9)
        categories = [
            'Revenue',
            'Margin',
            'Qty',
            'Discount',
            'Rating'
        ]
        fig = go.Figure()
        for cid, row in profil_norm.iterrows() : 
            seg_name = cluster_name[cid]
            values = row.tolist()
            values += [values[0]]
            hex_color = self.colors_segment.get(seg_name, '#94A3B8')
            rgb_map = {
                '#00C6A8': 'rgba(0, 198, 168, 0.25)',
                '#009BE5': 'rgba(0, 155, 229, 0.25)',
                '#0072FF': 'rgba(0, 114, 255, 0.25)'
            }
            rgba_color = rgb_map.get(hex_color, 'rgba(148, 163, 184, 0.25)')
            
            fig.add_trace(
                go.Scatterpolar(
                    r=values,
                    theta=categories + [categories[0]],
                    fill='toself',
                    name=seg_name,
                    line=dict(color=hex_color, width=2),
                    fillcolor=rgba_color
                )
            )
        fig.update_layout(
            polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0,1]
                )
            ),
            title='Segment Profile Radar'
        )
        return fig
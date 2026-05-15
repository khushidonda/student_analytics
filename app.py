import dash
from dash import dcc, html, Input, Output
import plotly.graph_objects as go
import random, numpy as np

app = dash.Dash(__name__, title="Student Performance Analytics", suppress_callback_exceptions=True)
random.seed(7); np.random.seed(7)

subjects     = ['Math','Statistics','Data Science','Python','SQL','Visualization','Big Data','ML Basics']
departments  = ['Computer Science','Data Science','Business Analytics','Information Systems']
semesters    = ['Spring 2023','Fall 2023','Spring 2024','Fall 2024']
grade_labels = ['A','B','C','D','F']
scores       = {'Spring 2023':[72,68,75,80,70,74,65,60],'Fall 2023':[75,71,78,83,73,77,68,63],'Spring 2024':[79,75,82,86,77,81,72,67],'Fall 2024':[83,79,86,90,81,85,76,71]}
grade_dist   = {s:[random.randint(10,30),random.randint(25,40),random.randint(15,25),random.randint(5,12),random.randint(2,7)] for s in subjects}
dept_enroll  = {'Spring 2023':[120,95,80,60],'Fall 2023':[130,105,88,65],'Spring 2024':[145,118,95,72],'Fall 2024':[162,130,108,80]}
pass_rates   = {s:[random.randint(70,92) for _ in subjects] for s in semesters}
gpa_ranges   = ['< 2.0','2.0–2.5','2.5–3.0','3.0–3.5','3.5–4.0']
gpa_by_dept  = {'Computer Science':[8,15,28,35,14],'Data Science':[5,12,25,38,20],'Business Analytics':[10,18,30,30,12],'Information Systems':[7,14,27,33,19]}
weeks        = [f'Wk {i}' for i in range(1,15)]
submit_z     = [[random.randint(60,100) for _ in subjects] for _ in weeks]
corr_subs    = ['Math','Stats','DS','Python','SQL','Viz']
corr_mat     = [[1.00,0.82,0.75,0.68,0.60,0.55],[0.82,1.00,0.78,0.65,0.58,0.60],[0.75,0.78,1.00,0.80,0.72,0.77],[0.68,0.65,0.80,1.00,0.85,0.70],[0.60,0.58,0.72,0.85,1.00,0.65],[0.55,0.60,0.77,0.70,0.65,1.00]]
n            = 120
attendance   = [random.randint(50,100) for _ in range(n)]
final_score  = [min(100,int(a*0.7+random.randint(-10,20))) for a in attendance]
stu_dept     = [random.choice(departments) for _ in range(n)]

# --- BENTO BOX LIGHT THEME ---
PRIMARY = '#4F46E5' # Indigo
SECONDARY = '#0EA5E9' # Sky
SUCCESS = '#10B981' # Emerald
WARNING = '#F59E0B' # Amber
DANGER = '#F43F5E' # Rose
PURPLE = '#8B5CF6' # Violet

PALETTE = [PRIMARY, SECONDARY, SUCCESS, WARNING, PURPLE, DANGER, '#F97316', '#14B8A6']

TEXT_MAIN = '#0F172A'
TEXT_MUTED = '#64748B'
BG_APP = '#F8FAFC'
CARD_BG = '#FFFFFF'
GRID_COLOR = '#F1F5F9'

BASE = dict(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family='Inter, system-ui, sans-serif', size=12, color=TEXT_MUTED),
    margin=dict(t=20, r=20, b=40, l=45),
    hoverlabel=dict(bgcolor='#0F172A', font=dict(size=13, family='Inter', color='white'), bordercolor='rgba(0,0,0,0)')
)
def ax(**k): return dict(gridcolor=GRID_COLOR, showline=False, zeroline=False, **k)

def card(children, style=None):
    st = {
        'background': CARD_BG,
        'borderRadius': '24px',
        'padding': '28px',
        'boxShadow': '0 10px 25px -5px rgba(15, 23, 42, 0.04), 0 4px 10px -6px rgba(15, 23, 42, 0.02)',
        'display': 'flex',
        'flexDirection': 'column'
    }
    if style: st.update(style)
    return html.Div(style=st, children=children)

def hdr(title, subtitle):
    return html.Div(style={'marginBottom':'20px'}, children=[
        html.H3(title, style={'margin':'0 0 6px', 'color':TEXT_MAIN, 'fontSize':'17px', 'fontWeight':'700', 'letterSpacing':'-0.3px'}),
        html.P(subtitle, style={'margin':0, 'color':TEXT_MUTED, 'fontSize':'13px'})
    ])

def met(label, val, delta, up=True, icon='📊'):
    color_theme = SUCCESS if up else DANGER
    bg_theme = f"rgba({16 if up else 244}, {185 if up else 63}, {129 if up else 94}, 0.1)"
    
    return card(style={'padding':'24px', 'flex':'1', 'minWidth':'200px', 'flexDirection':'row', 'alignItems':'center', 'gap':'20px'}, children=[
        html.Div(style={'width':'56px', 'height':'56px', 'borderRadius':'16px', 'background':bg_theme, 'color':color_theme, 'display':'flex', 'alignItems':'center', 'justifyContent':'center', 'fontSize':'24px'}, children=icon),
        html.Div([
            html.P(label, style={'margin':'0 0 4px', 'fontSize':'12px', 'color':TEXT_MUTED, 'fontWeight':'700', 'textTransform':'uppercase', 'letterSpacing':'0.5px'}),
            html.Div(style={'display':'flex', 'alignItems':'center', 'gap':'12px'}, children=[
                html.H2(val, style={'margin':0, 'fontSize':'28px', 'fontWeight':'800', 'color':TEXT_MAIN, 'letterSpacing':'-0.5px'}),
                html.Span(delta, style={'fontSize':'13px', 'fontWeight':'600', 'color':color_theme, 'backgroundColor':bg_theme, 'padding':'4px 10px', 'borderRadius':'12px'})
            ])
        ])
    ])

def fig_line(sem='Fall 2024'):
    fig=go.Figure()
    shown=semesters if sem=='all' else [sem]
    for i,s in enumerate(shown):
        fig.add_trace(go.Scatter(x=subjects,y=scores[s],name=s,mode='lines+markers',line=dict(color=PALETTE[i%len(PALETTE)],width=4,shape='spline'),marker=dict(size=10,line=dict(width=3,color='white')),hovertemplate='%{x}: %{y:.0f}%<extra>'+s+'</extra>'))
    fig.update_layout(**BASE); fig.update_layout(showlegend=True,legend=dict(orientation='h',y=-0.2,font=dict(size=12,color=TEXT_MAIN)),xaxis=ax(tickangle=-20),yaxis=ax(title='Avg score (%)',range=[50,100]))
    return fig

def fig_grade(subj='Math'):
    y=grade_dist[subj]
    fig=go.Figure(go.Bar(x=grade_labels,y=y,marker_color=[SUCCESS,PRIMARY,SECONDARY,WARNING,DANGER],marker_line=dict(width=0),text=y,textposition='outside',textfont=dict(color=TEXT_MAIN,size=12,weight='bold')))
    fig.update_layout(**BASE); fig.update_layout(showlegend=False,xaxis=ax(),yaxis=ax(title='Students'))
    return fig

def fig_radar(sem='Fall 2024'):
    s=sem if sem!='all' else 'Fall 2024'
    vals=scores[s]+[scores[s][0]]; theta=subjects+[subjects[0]]
    fig=go.Figure(go.Scatterpolar(r=vals,theta=theta,fill='toself',line=dict(color=PRIMARY,width=3),fillcolor='rgba(79, 70, 229, 0.15)'))
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',font=dict(family='Inter, sans-serif',size=11,color=TEXT_MUTED),margin=dict(t=30,r=30,b=30,l=30),polar=dict(bgcolor='rgba(0,0,0,0)',radialaxis=dict(range=[50,100],gridcolor=GRID_COLOR,tickfont=dict(size=10)),angularaxis=dict(gridcolor=GRID_COLOR,linecolor=GRID_COLOR)),showlegend=False)
    return fig

def fig_enroll(sem='Fall 2024'):
    s=sem if sem!='all' else 'Fall 2024'; y=dept_enroll[s]
    fig=go.Figure(go.Bar(x=departments,y=y,marker=dict(color=PALETTE[:4],line=dict(width=0),opacity=0.9),text=y,textposition='outside',textfont=dict(color=TEXT_MAIN,weight='bold')))
    fig.update_layout(**BASE); fig.update_layout(showlegend=False,margin=dict(t=16,r=16,b=60,l=50),xaxis=ax(tickangle=-15),yaxis=ax(title='Enrolled'))
    return fig

def fig_heatmap():
    fig=go.Figure(go.Heatmap(z=submit_z,x=subjects,y=weeks,colorscale=[[0,GRID_COLOR],[0.5,SECONDARY],[1,PRIMARY]],showscale=True,colorbar=dict(thickness=10,tickfont=dict(size=11,color=TEXT_MUTED))))
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',font=dict(family='Inter, sans-serif',size=11,color=TEXT_MUTED),margin=dict(t=16,r=80,b=60,l=60),xaxis=dict(tickangle=-20,side='bottom'))
    return fig

def fig_corr():
    fig=go.Figure(go.Heatmap(z=corr_mat,x=corr_subs,y=corr_subs,colorscale=[[0,GRID_COLOR],[0.5,PURPLE],[1,'#4C1D95']],zmin=0.5,zmax=1.0,text=[[f'{v:.2f}' for v in r] for r in corr_mat],texttemplate='%{text}',textfont=dict(color='white',size=11),showscale=True,colorbar=dict(thickness=10,tickfont=dict(size=11,color=TEXT_MUTED))))
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',font=dict(family='Inter, sans-serif',size=11,color=TEXT_MUTED),margin=dict(t=16,r=80,b=40,l=60))
    return fig

def fig_scatter():
    dcol={d:c for d,c in zip(departments,PALETTE)}; fig=go.Figure()
    for dept in departments:
        idx=[i for i,d in enumerate(stu_dept) if d==dept]
        fig.add_trace(go.Scatter(x=[attendance[i] for i in idx],y=[final_score[i] for i in idx],name=dept,mode='markers',marker=dict(size=12,color=dcol[dept],opacity=0.8,line=dict(width=2,color='white'))))
    fig.update_layout(**BASE); fig.update_layout(showlegend=True,legend=dict(orientation='h',y=-0.3,font=dict(size=12,color=TEXT_MAIN)),xaxis=ax(title='Attendance (%)'),yaxis=ax(title='Final score'))
    return fig

def fig_gpa():
    fig=go.Figure()
    for dept in departments: fig.add_trace(go.Bar(name=dept,x=gpa_ranges,y=gpa_by_dept[dept]))
    fig.update_layout(**BASE); fig.update_layout(barmode='group',showlegend=True,legend=dict(orientation='h',y=-0.3,font=dict(size=12,color=TEXT_MAIN)),margin=dict(t=16,r=16,b=60,l=50),xaxis=ax(),yaxis=ax(title='Students'),colorway=PALETTE)
    return fig

def fig_risk():
    fig=go.Figure(go.Pie(labels=['Low Risk','Medium Risk','High Risk'],values=[68,22,10],hole=0.6,marker=dict(colors=[SUCCESS,WARNING,DANGER],line=dict(color=CARD_BG,width=4)),textinfo='label+percent',textfont=dict(size=13,color='white',weight='bold')))
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',font=dict(family='Inter, sans-serif',size=12,color=TEXT_MAIN),showlegend=False,margin=dict(t=16,r=8,b=8,l=8))
    return fig

def fig_pass():
    fig=go.Figure()
    for i,s in enumerate(semesters): fig.add_trace(go.Scatter(x=subjects,y=pass_rates[s],name=s,mode='lines+markers',line=dict(color=PALETTE[i],width=3,shape='spline'),marker=dict(size=10,line=dict(width=3,color='white'))))
    fig.update_layout(**BASE); fig.update_layout(showlegend=True,legend=dict(orientation='h',y=-0.3,font=dict(size=12,color=TEXT_MAIN)),margin=dict(t=16,r=16,b=60,l=50),xaxis=ax(tickangle=-20),yaxis=ax(title='Pass rate (%)',range=[60,100]))
    return fig

def nav_bar(active):
    def btn(lbl, href, is_active):
        return dcc.Link(lbl, href=href, style={
            'padding':'10px 24px', 'borderRadius':'16px', 'textDecoration':'none', 'fontSize':'14px', 'fontWeight':'700',
            'background': PRIMARY if is_active else 'transparent',
            'color': 'white' if is_active else TEXT_MUTED,
            'transition': 'all 0.2s', 'display':'inline-block'
        })
    return html.Div(style={'background':CARD_BG, 'padding':'6px', 'borderRadius':'20px', 'boxShadow':'0 4px 10px -2px rgba(15,23,42,0.05)', 'display':'flex', 'gap':'4px', 'border':f'1px solid rgba(0,0,0,0.02)'}, children=[
        btn('Overview', '/', active=='/'),
        btn('Deep Analytics', '/deep', active=='/deep')
    ])

page1 = html.Div(id='page1', className='fade-in', children=[
    html.Div(style={'display':'grid', 'gridTemplateColumns':'repeat(4, 1fr)', 'gap':'24px', 'marginBottom':'24px'}, children=[
        met('Total Students', '2,840', '↑ 11%', icon='🎓'),
        met('Avg GPA', '3.12', '↑ 0.08', icon='📈'),
        met('Pass Rate', '84.2%', '↑ 2.1%', icon='✅'),
        met('At-Risk', '10%', '↓ 1.5%', up=False, icon='⚠️'),
    ]),
    
    html.Div(style={'display':'flex','gap':'20px','alignItems':'center','marginBottom':'24px','background':CARD_BG,'padding':'16px 24px','borderRadius':'20px','border':'1px solid rgba(0,0,0,0.02)','boxShadow':'0 4px 10px -2px rgba(15,23,42,0.03)'}, children=[
        html.Div([
            html.Label('Select Semester:', style={'fontSize':'12px','color':TEXT_MUTED,'fontWeight':'700','display':'block','marginBottom':'6px','textTransform':'uppercase','letterSpacing':'0.5px'}),
            dcc.Dropdown(id='dd-sem',options=[{'label':x,'value':x} for x in semesters]+[{'label':'All Semesters','value':'all'}],value='Fall 2024',clearable=False,style={'width':'200px'})
        ]),
        html.Div([
            html.Label('Select Subject:', style={'fontSize':'12px','color':TEXT_MUTED,'fontWeight':'700','display':'block','marginBottom':'6px','textTransform':'uppercase','letterSpacing':'0.5px'}),
            dcc.Dropdown(id='dd-subj',options=[{'label':x,'value':x} for x in subjects],value='Math',clearable=False,style={'width':'200px'})
        ])
    ]),
    
    html.Div(style={'display':'grid', 'gridTemplateColumns':'2fr 1fr', 'gap':'24px', 'marginBottom':'24px'}, children=[
        card(children=[hdr('Average Score Timeline', 'Tracking subject performance across semesters'), dcc.Graph(id='g-line', figure=fig_line(), config={'displayModeBar':False}, style={'height':'320px'})]),
        card(children=[hdr('Grade Distribution', 'A-F counts for selected subject'), dcc.Graph(id='g-grade', figure=fig_grade(), config={'displayModeBar':False}, style={'height':'320px'})])
    ]),
    
    html.Div(style={'display':'grid', 'gridTemplateColumns':'1fr 2fr', 'gap':'24px'}, children=[
        card(children=[hdr('Subject Radar', 'Performance profile across subjects'), dcc.Graph(id='g-radar', figure=fig_radar(), config={'displayModeBar':False}, style={'height':'300px'})]),
        card(children=[hdr('Department Enrollment', 'Total registered students by major'), dcc.Graph(id='g-enroll', figure=fig_enroll(), config={'displayModeBar':False}, style={'height':'300px'})])
    ])
])

page2 = html.Div(id='page2', className='fade-in', children=[
    html.Div(style={'display':'grid', 'gridTemplateColumns':'repeat(4, 1fr)', 'gap':'24px', 'marginBottom':'24px'}, children=[
        met('Avg Attendance', '79.4%', '↑ 3.2%', icon='🗓️'),
        met('Submit Rate', '87.1%', '↑ 1.8%', icon='📝'),
        met('High-Risk Students', '284', '↓ 42', up=False, icon='🚨'),
        met('Top Subject', 'Python', '90% Avg', icon='⭐'),
    ]),
    
    card(style={'marginBottom':'24px'}, children=[hdr('Assignment Submission Heatmap', 'Week by week timely completion %'), dcc.Graph(figure=fig_heatmap(), config={'displayModeBar':False}, style={'height':'360px'})]),
    
    html.Div(style={'display':'grid', 'gridTemplateColumns':'1fr 1fr', 'gap':'24px', 'marginBottom':'24px'}, children=[
        card(children=[hdr('Score Correlation Matrix', 'How subject scores relate to each other'), dcc.Graph(figure=fig_corr(), config={'displayModeBar':False}, style={'height':'320px'})]),
        card(children=[hdr('Dropout Risk Profile', 'Proportion of students by predicted risk tier'), dcc.Graph(figure=fig_risk(), config={'displayModeBar':False}, style={'height':'320px'})])
    ]),
    
    html.Div(style={'display':'grid', 'gridTemplateColumns':'1fr 1fr', 'gap':'24px', 'marginBottom':'24px'}, children=[
        card(children=[hdr('Attendance Impact on Score', 'Scatter plot comparing attendance and final performance'), dcc.Graph(figure=fig_scatter(), config={'displayModeBar':False}, style={'height':'320px'})]),
        card(children=[hdr('GPA Distribution by Major', 'Count of students across GPA brackets'), dcc.Graph(figure=fig_gpa(), config={'displayModeBar':False}, style={'height':'320px'})])
    ]),
    
    card(children=[hdr('Long-Term Pass Rate Trend', 'Tracking cohort pass rates across 4 semesters'), dcc.Graph(figure=fig_pass(), config={'displayModeBar':False}, style={'height':'280px'})])
])

app.layout = html.Div(
    style={'fontFamily':'Inter, system-ui, sans-serif', 'background':BG_APP, 'minHeight':'100vh', 'color':TEXT_MAIN, 'padding':'40px', 'display':'flex', 'justifyContent':'center'},
    children=[
        dcc.Location(id='url', refresh=False),
        html.Div(style={'width':'100%', 'maxWidth':'1400px'}, children=[
            
            # Header Row
            html.Div(style={'display':'flex', 'justifyContent':'space-between', 'alignItems':'center', 'marginBottom':'40px', 'flexWrap':'wrap', 'gap':'20px'}, children=[
                html.Div([
                    html.H1('Student Analytics', style={'margin':'0 0 6px', 'fontSize':'32px', 'fontWeight':'800', 'color':TEXT_MAIN, 'letterSpacing':'-1px'}),
                    html.P('Academic Year 2023–2024 Performance Overview', style={'margin':0, 'color':TEXT_MUTED, 'fontSize':'15px', 'fontWeight':'500'})
                ]),
                html.Div(id='nav-container')
            ]),
            
            # Content Container
            page1,
            page2
        ])
    ]
)

@app.callback(
    Output('nav-container','children'), 
    Output('page1','style'), 
    Output('page2','style'), 
    Input('url','pathname')
)
def render(path):
    is_deep = path == '/deep'
    nav = nav_bar('/deep' if is_deep else '/')
    
    s1 = {'display':'none'} if is_deep else {}
    s2 = {} if is_deep else {'display':'none'}
    
    return nav, s1, s2

@app.callback(
    Output('g-line','figure'), Output('g-grade','figure'), Output('g-radar','figure'), Output('g-enroll','figure'),
    Input('dd-sem','value'), Input('dd-subj','value')
)
def update_charts(sem,subj):
    sem=sem or 'Fall 2024'; subj=subj or 'Math'
    return fig_line(sem), fig_grade(subj), fig_radar(sem), fig_enroll(sem)

if __name__ == '__main__':
    app.run(debug=True, port=8050)

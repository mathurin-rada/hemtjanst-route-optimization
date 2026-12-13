import streamlit as st
import pandas as pd
from model import load, optimize, schedule, clock
st.set_page_config(page_title='Ruttplanering – hemtjänst', layout='wide')
st.title('Simulerad ruttplanering – hemtjänst')
st.caption('15 simulerade besök • uppskattade cykeltider • inga verkliga patientuppgifter')
@st.cache_data
def run(v): return schedule(v), schedule(optimize(v))
a,b=run(load())
x,y=a[1],b[1]
c=st.columns(3)
c[0].metric('Restid', f"{y['travel']} min", f"{y['travel']-x['travel']} min", delta_color='inverse')
c[1].metric('Försenade besök', y['late_visits'], y['late_visits']-x['late_visits'], delta_color='inverse')
c[2].metric('Vårdtid', f"{y['care']} min", 'Oförändrad', delta_color='off')
metrics=pd.DataFrame([x,y],index=['Baseline','Optimerad']).rename(columns={'travel':'Restid','care':'Vårdtid','late':'Total försening','late_visits':'Försenade besök','finish':'Sluttid','overtime':'Övertid'})
st.bar_chart(metrics[['Restid','Total försening','Övertid']],stack=False)
metrics['Sluttid']=metrics['Sluttid'].map(clock)
st.dataframe(metrics)
for name,(rows,m) in [('Baseline',a),('Optimerad',b)]:
 st.subheader(name)
 df=pd.DataFrame(rows); df['start']=df['start'].map(clock); df['end']=df['end'].map(clock)
 df=df.rename(columns={'id':'Besök','travel':'Restid (min)','start':'Start','end':'Slut','late':'Försening (min)','care':'Vårdtid (min)'})
 st.dataframe(df)
 st.download_button('Ladda ner '+name,df.to_csv(index=False),name+'.csv')
st.caption('Modellantaganden: 12 km/h, 20 % omväg, rast 11:30–12:00. Resultatet gäller endast simuleringen.')

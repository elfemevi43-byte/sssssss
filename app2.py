import streamlit as st
import pandas as pd
from streamlit_geolocation import streamlit_geolocation
from datetime import datetime

st.title("Evaluación Rápida de Vulnerabilidad Sísmica")

# -------------------------------------------------
# CARGAR CSV VS30
# -------------------------------------------------

@st.cache_data
def cargar_csv():
    return pd.read_csv("vs30_reducido.csv")

vs30_data = cargar_csv()

clasificacion_suelo = {
    0: "D", 1: "E", 2: "C", 3: "C",
    4: "D", 5: "D", 6: "A", 7: "C",
    8: "D", 9: "D", 10: "C", 11: "D",
    12: "D", 13: "D"
}

def obtener_suelo(lat, lon):
    try:
        vs30_data["dist"] = (vs30_data["lat"] - lat)**2 + (vs30_data["lon"] - lon)**2
        punto = vs30_data.loc[vs30_data["dist"].idxmin()]
        valor = int(punto["valor"])
        return clasificacion_suelo.get(valor, None)
    except:
        return None

# -------------------------------------------------
# TABLAS POR NIVEL DE SISMICIDAD
# -------------------------------------------------

tablas = {
    "Bajo": {
        "DES": {
            "Cercha de acero (AC/CE)": {
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0
            },
            "Portico arriostrado de acero(AC/PA)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Portico resistente a momento de acero(AC/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Muro reforzado de concreto(CR/MR)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Portico resistente a momento de concreto(CR/PRM)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Sistema combinado concreto(CR/SC)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
                       
        },
        "DMO": {
            "Cercha de acero(AC/CE)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico arriostrado de acero(AC/PA)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento de acero(AC/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro reforzado de concreto(CR/MR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento de concreto(CR/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Sistema combinado de concreto(CR/SC)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro confinado de mamposteria de arcilla cocida(MA/MC)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro reforzado de arcilla cocida(MA/MR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            }               
            
        },
        "DMI": {
            "Portico arriostrado de acero(AC/PA)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente de momento de acero(AC/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro reforzado de concreto(CR/MR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento de concreto(CR/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Sistema combinado de concreto(CR/SC)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            }
        },        
        "ND": {
            "Muro no reforzado de adobe(AD/MNR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro no reforzado de barenque(BQ/MDR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento + mamposteria de concreto(CR/PRMM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro no reforzado de mamposteria de arcilla cocida(MA/MNR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro no reforzado de madera(MD/MNR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            }
        }
    },
    "Intermedio": {
        "DES": {
            "Cercha de acero (AC/CE)": {
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0
            },
            "Portico arriostrado de acero(AC/PA)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Portico resistente a momento de acero(AC/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Muro reforzado de concreto(CR/MR)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Portico resistente a momento de concreto(CR/PRM)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Sistema combinado concreto(CR/SC)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
                       
        },
        "DMO": {
            "Cercha de acero(AC/CE)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico arriostrado de acero(AC/PA)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento de acero(AC/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro reforzado de concreto(CR/MR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento de concreto(CR/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Sistema combinado de concreto(CR/SC)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro confinado de mamposteria de arcilla cocida(MA/MC)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro reforzado de arcilla cocida(MA/MR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            }              
            
        },
        "DMI": {
            "Portico arriostrado de acero(AC/PA)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente de momento de acero(AC/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro reforzado de concreto(CR/MR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento de concreto(CR/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Sistema combinado de concreto(CR/SC)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            }
        },
        "ND": {
            "Muro no reforzado de adobe(AD/MNR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro no reforzado de barenque(BQ/MDR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento + mamposteria de concreto(CR/PRMM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro no reforzado de mamposteria de arcilla cocida(MA/MNR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro no reforzado de madera(MD/MNR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            }
        }
    },
    "Alto": {
        "DES": {
            "Cercha de acero (AC/CE)": {
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0
            },
            "Portico arriostrado de acero(AC/PA)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Portico resistente a momento de acero(AC/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Muro reforzado de concreto(CR/MR)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Portico resistente a momento de concreto(CR/PRM)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
            "Sistema combinado concreto(CR/SC)":{
                "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0                
            },
                       
        },
        "DMO": {
            "Cercha de acero(AC/CE)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico arriostrado de acero(AC/PA)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento de acero(AC/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro reforzado de concreto(CR/MR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento de concreto(CR/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Sistema combinado de concreto(CR/SC)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro confinado de mamposteria de arcilla cocida(MA/MC)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro reforzado de arcilla cocida(MA/MR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            }               
            
        },
        "DMI": {
            "Portico arriostrado de acero(AC/PA)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente de momento de acero(AC/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro reforzado de concreto(CR/MR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento de concreto(CR/PRM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Sistema combinado de concreto(CR/SC)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            }
        },
        "ND": {
            "Muro no reforzado de adobe(AD/MNR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro no reforzado de barenque(BQ/MDR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Portico resistente a momento + mamposteria de concreto(CR/PRMM)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro no reforzado de mamposteria de arcilla cocida(MA/MNR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            },
            "Muro no reforzado de madera(MD/MNR)":{
                 "So": 3,
                "Suelo": {"A":0.4,"B":0.2,"C":0,"D":-0.2,"E":-0.4},
                "Pisos":{"1-3":0.3,"+4":-0.2},
                "Smin":2.0 
            }
        }
    },
}

# -------------------------------------------------
# GEOLOCALIZACIÓN (PRIMERO)
# -------------------------------------------------

st.subheader("Geolocalización")

location = streamlit_geolocation()

suelo_detectado = None
lat = None
lon = None

if location and location["latitude"] is not None:

    lat = location["latitude"]
    lon = location["longitude"]

    st.success(f"Ubicación detectada: {lat:.5f}, {lon:.5f}")

    suelo_detectado = obtener_suelo(lat, lon)

    if suelo_detectado:
        st.info(f"Tipo de suelo detectado: {suelo_detectado}")
    else:
        st.warning("No se pudo determinar el tipo de suelo.")

# -------------------------------------------------
# FLUJO 
# -------------------------------------------------

if suelo_detectado:

    nivel_disipacion = st.selectbox(
        "Nivel de disipación",
        ["DES","DMI","DMO","ND"]
    )

    nivel_sismicidad = st.selectbox(
        "Nivel de sismicidad",
        ["Bajo","Intermedio","Alto"]
    )

    if nivel_disipacion in tablas[nivel_sismicidad]:

        tipologia = st.selectbox(
            "Tipología estructural",
            list(tablas[nivel_sismicidad][nivel_disipacion].keys())
        )

        pisos = st.number_input("Número de pisos", min_value=1, max_value=50, value=1)

# -------------------------------------------------
# SESIÓN
# -------------------------------------------------

if "evaluaciones" not in st.session_state:
    st.session_state.evaluaciones = []

# -------------------------------------------------
# CÁLCULO
# -------------------------------------------------

if suelo_detectado and st.button("Calcular y Guardar Evaluación"):

    datos = tablas[nivel_sismicidad][nivel_disipacion][tipologia]

    So = datos["So"]
    Ms = datos["Suelo"][suelo_detectado]

    if pisos <= 3:
        Mp = datos["Pisos"]["1-3"]
        rango = "1-3 pisos"
    else:
        Mp = datos["Pisos"]["+4"]
        rango = "4 o más pisos"

    Smin = datos["Smin"]

    Score = So + Ms + Mp

    st.subheader("Resultados")

    st.write("Puntaje base (So):", So)
    st.write("Modificador por suelo:", Ms)
    st.write(f"Modificador por altura ({rango}):", Mp)

    st.success(f"Puntaje final: {round(Score,2)}")
    st.write("Puntaje mínimo admisible:", Smin)

    if Score < Smin:
        estado = "Requiere evaluación detallada"
        st.error(estado)
    else:
        estado = "No requiere evaluación detallada"
        st.success(estado)

    st.session_state.evaluaciones.append({
        "Fecha": datetime.now(),
        "Latitud": lat,
        "Longitud": lon,
        "Nivel Disipación": nivel_disipacion,
        "Nivel Sismicidad": nivel_sismicidad,
        "Tipología": tipologia,
        "Suelo": suelo_detectado,
        "Pisos": pisos,
        "So": So,
        "Ms": Ms,
        "Mp": Mp,
        "Score": round(Score,2),
        "Smin": Smin,
        "Resultado": estado
    })

# -------------------------------------------------
# HISTORIAL + EXCEL
# -------------------------------------------------

if len(st.session_state.evaluaciones) > 0:

    st.subheader("📋 Historial de Evaluaciones")

    df = pd.DataFrame(st.session_state.evaluaciones)
    st.dataframe(df)

    archivo = "evaluaciones_vulnerabilidad.xlsx"
    df.to_excel(archivo, index=False)

    with open(archivo, "rb") as f:
        st.download_button(
            "📥 Descargar Excel",
            f,
            file_name="evaluaciones_vulnerabilidad.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
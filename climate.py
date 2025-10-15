import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def query_climate(df: pd.DataFrame, country: str, year_begin: int, year_end: int, month: int) -> pd.DataFrame:
    """
    Filter climate data for a country and year range, and uses VALUE{month} colummn for Temp.
    Expects columns: NAME, LATITUDE, LONGITUDE, Country, Year, VALUE1..VALUE12.
    Returns: NAME, LATITUDE, LONGITUDE, Country, Year, Month, Temp.
    """
    base = ["NAME", "LATITUDE", "LONGITUDE", "Country", "Year"]
    m = f"VALUE{month}"
    mask = (df["Country"].str.casefold() == country.casefold()) & df["Year"].between(year_begin, year_end) #Filters out country and years
    out = df.loc[mask, base + [m]].rename(columns={m: "Temp"}).assign(Month=month) #Makes Value columns temp for chosen month and creates a month column
    out = out.loc[:, base + ["Month", "Temp"]] #reorders columns as specified
    return out

def get_mean_temp(df: pd.DataFrame, country: str, year_begin: int, year_end: int, month: int) -> pd.DataFrame:
    """
    Add Mean_Temp: per-station avg of VALUE{month} over starting year to ending year for the country.
    Expects columns: NAME, LATITUDE, LONGITUDE, Country, Year, VALUE1..VALUE12.
    Returns: NAME, LATITUDE, LONGITUDE, Country, Year, Month, Temp, Mean_Temp
    """
    base = ["NAME", "LATITUDE", "LONGITUDE", "Country", "Year"]
    m = f"VALUE{month}"
    mask = (df["Country"].str.casefold() == country.casefold()) & df["Year"].between(year_begin, year_end)                  
    out = df.loc[mask, base + [m]].rename(columns={m: "Temp"}).assign(Month=month)   # filter rows like fucntion above
    keys = ["NAME", "LATITUDE", "LONGITUDE"] 
    out.loc[mask, "Mean_Temp"] = out.loc[mask].groupby(keys)["Temp"].transform("mean").round(2) # Group by year and location and then find average over years
    out = out.loc[:, base + ["Month", "Temp", "Mean_Temp"]] #order columns
    return out

def temperature_plot(df: pd.DataFrame, country: str, year_begin: int, year_end: int, month: int) -> go.Figure:
    stations = get_mean_temp(df, country, year_begin, year_end, month)
    fig = px.scatter_map(stations,
                        title="test",
                        lat="LATITUDE", 
                        lon="LONGITUDE",
                        color="Mean_Temp",
                        hover_name="NAME",
                        hover_data="Mean_Temp",
                        map_style="open-street-map",
                        zoom=4)
    fig.update_layout(margin={"r": 0,"t": 0,"l": 0,"b": 0})
    return fig
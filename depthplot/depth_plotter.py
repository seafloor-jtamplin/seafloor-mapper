
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

st.title("Depth Plotter Web App")

lat_input = st.text_input("Enter Latitudes (comma-separated):")
lon_input = st.text_input("Enter Longitudes (comma-separated):")
depth_input = st.text_input("Enter Depths (comma-separated):")

if st.button("Plot"):
    try:
        latitudes = list(map(float, lat_input.split(',')))
        longitudes = list(map(float, lon_input.split(',')))
        depths = list(map(float, depth_input.split(',')))

        if not (len(latitudes) == len(longitudes) == len(depths)):
            st.error("Latitude, Longitude, and Depth lists must be of the same length.")
        else:
            norm = mcolors.Normalize(vmin=min(depths), vmax=max(depths))
            cmap = plt.cm.get_cmap('Blues')

            fig, ax = plt.subplots(figsize=(8, 6))
            scatter = ax.scatter(longitudes, latitudes, c=depths, cmap=cmap, norm=norm, s=100, edgecolors='black')
            plt.colorbar(scatter, ax=ax, label='Depth')
            ax.set_xlabel('Longitude')
            ax.set_ylabel('Latitude')
            ax.set_title('Depth by Position')
            ax.grid(True)

            st.pyplot(fig)

    except ValueError:
        st.error("Please enter valid numeric values separated by commas.")

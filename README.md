# Healthcare Accessibility Mapping in Dera Ghazi Khan Local Government Area, Punjab, Pakistan

This project explores healthcare accessibility across wards in Dera Ghazi Khan Local Government Area, identifying communities located more than 7 km from health facilities using GIS and spatial analysis.

## Project focus:
Identifying wards in Dera Ghazi Khan Local Government Area, Punjab, Pakistan, located more than 7 km from a health facility using GIS, spatial analysis, and Python.

 
 MUHAMMAD SALEEM BAIG

 See project-brief.md for the full brief.

 ## The Question

 Which wards in Dera Ghazi Khan Local Government Area, Punjab, are more than 7 km from a health facility?

 ## What's in here

 ```
 <project-name>/
 |__docs/
 |    |__ 01-project-brief.md             week 1
 |    |__ 02-data-notes.md                week 2
 |    |__ 03-data-preparation.md          week 3
 |    |__ 04-month-1-summary.md           week 4
 |    |__ hello.py                        week 5
 |    |__ check.py                        week 6
 |    |__ analyse.py                      week 7
 |    |__ inspect_data.py                 week 8
 |    |__ summary.py                      week 9
 |__data/
 |     |__ raw/         Downloaded, not committ
 |     |__ processed/   Outputs,  not committed
 |__ scripts/
 |__ requirements.txt   

````    

## How to run it

### Progress

 -  Week 1, project brief with a source link for every dataset

 - Week 2, data downloaded, opened and described

 - Week 3, reprojected, clipped and quality checked

 - Week 4, first spatial analysis, checked four ways

 - week 5, python setup and environment preparation

 - week 6, set up the project with uv and added pandas. check.py prints the pandas version.

 - week 7, analyse.py reads ward csv, convert each area and classifies each ward

 - week 8, created a function that inspect data, provide the highest, lowest value and count of the column

 - week 9, refractoring code from week 8 and created a function that readfile, cleanfile, summarise and all call all the functions together

 - week 10, GeoPandas loaded, checked, joined and mapped

 - week 11, Reprojection, Spatial Operation and fix geometry

 - week 12, inspect raster data, clipped raster, zonal statistics, NDVI and reproject raster

 - week 13, batch processing CSV files, coordinate validation, point geometry creation, CRS transformation, GeoPackage outputs, error handling and logging

 ## Summary_Month 01
 Completed Weeks 1–4: Defined the project brief and documented dataset sources, downloaded and explored the data, prepared and quality-checked spatial datasets, and conducted the first spatial analysis, validating the results through four checks.

 ## Summary_Month 02
 Completed Weeks 5–9: Set up the Python environment, configured the project using uv and pandas, developed ward-level data analysis and classification scripts, created functions to inspect data and calculate summary statistics, and refactored the code into reusable functions for reading, cleaning, and summarizing data.

##  Month 03 Geospatial Python Automation
- week 10, GeoPandas loaded, checked, joined and mapped my make_map.py in code
- week 11, CRS, spatial operations, facility reach, reprojection to EPSG:32642 and fix geometry 
- week 12, inspect raster data, clipped raster, zonal statistics, NDVI and reproject raster
- week 13, batch processing CSV files, coordinate validation, point geometry creation, CRS transformation, GeoPackage outputs, error handling and logging
 
## independent challenge

###  1.  Batch Processing of Health Facilities
datasets were processed automatically using my_batch.py. CSV coordinates were converted into point geometries, reprojected from EPSG:4326 to EPSG:32642, and saved as individual GeoPackage files.

|  **LGA**  |  **Facilities Processed** |
| --- |  --- |

|  D.G Khan     |   8  |
| ------: | -----|

|  Layyah   |   8   |
| -----: | -----|

|  Muzaffargarh   |   9  |
| ----: | -----|


| **Total**  |  **25**  |
|  -----: | -----|




### 2. Batch Processing Summary


Successfully processed 3 CSV files containing 25 health facilities. Processing results were recorded in a summary CSV and log file.

### 3. Error Handling and Validation

A deliberate failure test using a CSV file with missing Longitude and Latitude fields was prepared to test input validation and error logging.


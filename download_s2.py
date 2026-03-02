import ee

ee.Initialize()

# Define study area
study_area = ""

# Define 2024 time range
start_date = '2024-01-01'
end_date = '2024-12-31'

# Load Sentinel-2 surface reflectance collection
collection = ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED') \
    .filterBounds(study_area) \
    .filterDate(start_date, end_date) \
    .select([
        'B1', 'B2', 'B3', 'B4',
        'B5', 'B6', 'B7', 'B8',
        'B8A', 'B9', 'B11', 'B12'
    ])

# Reduce the collection to a median composite
image = collection.median()

# Export the image to Google Drive
task = ee.batch.Export.image.toDrive(
    image=image,
    description='S2_SR_2024_AOI',
    folder='GEE_Exports',
    fileNamePrefix='S2_SR_2024',
    region=study_area,
    scale=10,
    maxPixels=1e13
)

task.start()

print("Export task started. Check Google Earth Engine Tasks tab for progress.")
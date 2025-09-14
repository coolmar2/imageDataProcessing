import math

# Constants
object_distance = 18  # Distance from lens to object in inches
object_size = 3.5 / 2.54  # Diameter of the bottle cap in inches (converted from cm to inches)
sensor_resolution = 1220  # Image resolution in pixels
sensor_size = 0.35  # Assume a sensor size in inches (can vary based on the camera sensor)
image_distance = 0.7  # Assume distance to sensor (in inches, can vary)

# Magnification
magnification = sensor_size / object_size

# Calculate focal length using thin lens equation
focal_length = (object_distance * image_distance) / (object_distance + image_distance)

# Verify if the focal length is suitable for the application
required_image_size = magnification * object_size
pixel_size = sensor_size / sensor_resolution  # size of each pixel
image_in_pixels = required_image_size / pixel_size

# Display results
print("Calculated focal length:", focal_length, "inches")
print("Required image size on sensor:", required_image_size,  "inches")
print("Image size in pixels:", image_in_pixels, "pixels")

# Verify if the calculated image size matches the resolution requirement
if image_in_pixels <= sensor_resolution:
    print("The focal length is suitable for this application.")
else:
    print("The focal length is not suitable. Adjust the camera distance or lens.")

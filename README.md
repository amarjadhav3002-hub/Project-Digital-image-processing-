-> Developed a digital image processing project using Python and OpenCV for processing and analyzing satellite imagery.    
-> Implemented image operations including image loading, rotation, pixel manipulation, grayscale processing, thresholding, and image transformations.
main code : code.py
-> Used hsv to detect water bodies, vegetation ,road and building in the image .In code we take .tif image as input and returns the output image of the particular object detection and their masks . 

-> TO run this code in linux you have to use following commands
# 1. Install Python's virtual environment tool (only needed once)
sudo apt install python3-venv
# 2. Create the virtual environment named dip_env in your home folder
python3 -m venv ~/dip_env
# 3. Activate it
source ~/dip_env/bin/activate
# 4. Install OpenCV and NumPy inside the active environment
pip install opencv-python numpy
# 5. Run program 
pyrhon3 hsv_tif.py

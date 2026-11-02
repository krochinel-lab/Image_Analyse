# %%Import the necessary libraries for image processing

#.1 the numeric Standard-Library numpy
import numpy as np

#.2 Opencv
import cv2

#Matplotlib
import matplotlib.pyplot as plt

# %% Load the provided test image using OpenCV
test_img = cv2.imread("C:/Users/DELL/Desktop/Bildanalysis/TestImage.png")
if test_img is None :
    raise FileNotFoundError( "Bild Nicht gefunden")  


#.1 Find the image size
width = test_img.shape[1]
heigth = test_img.shape[0]

#.2 create teh output image (optional)
cv2.namedWindow("Ausgabebild",cv2.WINDOW_NORMAL)
#.3 Scaling the Window to the image size
cv2.resizeWindow("Ausgabebild",width,heigth)
#.4 Displaz the image using OpenCV
cv2.imshow("Ausgebebild",test_img)
#.5 Image stands and waits for a touch from the keyboard
cv2.waitKey(0)
#.6 Tidy up all the pictures
cv2.destroyAllWindows() 

# %% Display the provided image using Matplotlib
plt.imshow(test_img)
plt.show()

# %% Fix the issue you observed by using convert-color-function
convert_test_img=cv2.cvtColor(test_img,cv2.COLOR_BGR2RGB)
plt.imshow(convert_test_img)
plt.show()

# %%Separate each color channel of the image
#Red channel
R =convert_test_img[:, :, 0]
#green channel
G =convert_test_img[:, :, 1]
#blue channel
B =convert_test_img[:, :, 2]

#%% Display each color of channel
figure,channel=plt.subplots(1,3,figsize=(10,10))
channel[0].imshow(R,cmap="gray")
channel[0].set_title("Red_channel") 
channel[1].imshow(G,cmap="gray")
channel[1].set_title("Green_channel")
channel[2].imshow(B,cmap="gray")
channel[2].set_title("Blue_channel")
plt.show()

#%% Display the image in Hue_Saturation_Value-channel by using convert-color-function
hsv_image = cv2.cvtColor(test_img,cv2.COLOR_BGR2HSV)
H = hsv_image[:,:,0].copy()
S = hsv_image[:,:,1].copy()
V =hsv_image[:,:,2].copy()

figure , channel = plt.subplots(1,3,figsize=(10,10))
channel[0].imshow(H,cmap="gray")
channel[0].set_title("Hue_channel") 
channel[1].imshow(S,cmap="gray")
channel[1].set_title("Saturation_channel")
channel[2].imshow(V,cmap="gray")
channel[2].set_title("Value_channel")
plt.show()
 
 
# %% For instance How to show the min and max value of Hue-channel
min_Hue = np.min(H) 
max_Hue = np.max(H) 
print('minimal value of Hue : %.2f /t/t maximal value of Hue : %.2f' %(min_Hue,max_Hue)) 

# %% Hue Channel masking Function
#first convert the image value in flaot
hsv_image_float = hsv_image.astype(np.float32)

H_float = hsv_image_float[:,:,0].copy()
S_float = hsv_image_float[:,:,1].copy()
V_float = hsv_image_float[:,:,2].copy()
#then the function
def isoleted(H_float, V_float ,limit_low,limit_high) :
 
 mask = np.zeros(H_float.shape,dtype = np.uint8)
 mask[(H_float >=limit_low)&(H_float< limit_high)&(V_float>100.0)] =255
 
 return mask

#%% mask the different color
#mask the green 
mask_green = isoleted(H_float, V_float ,35.0 ,85.0) 

#mask the blue
mask_blue = isoleted(H_float, V_float ,100.0 , 140.0)

#mask the yelow
mask_yellow = isoleted(H_float, V_float  ,20.0 ,35.0)

#mask the Red
mask_red1 = isoleted(H_float, V_float ,0.0 ,10.0)
mask_red2 = isoleted(H_float, V_float ,170.0 ,179.0)

mask_red =cv2.bitwise_or(mask_red1 , mask_red2)


# %% Display the mask

figure , mask_axis = plt.subplots(1,4,figsize=(10,10))
mask_axis[0].imshow(mask_red,cmap="gray")
mask_axis[0].set_title("mask_red") 
mask_axis[1].imshow(mask_yellow,cmap="gray")
mask_axis[1].set_title("mask_yellow")
mask_axis[2].imshow(mask_blue,cmap="gray")
mask_axis[2].set_title("mask_blue")
mask_axis[3].imshow(mask_green,cmap="gray")
mask_axis[3].set_title("mask_green")

plt.show()

#%% Display the Original Image with Overlaid Frame around of yellow
#find the position of the top-left pixel
# ...and the position of the bottom-right pixel to create a frame

yellow_positons = np.argwhere(mask_yellow==255)

top ,left =np.min(yellow_positons,axis=0)
bottom ,right =np.max(yellow_positons,axis=0)

cv2.rectangle(convert_test_img,(left,top),(right,bottom),(255,0,255),3)

plt.imshow(convert_test_img)
plt.show()
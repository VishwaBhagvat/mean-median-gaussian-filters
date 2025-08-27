import cv2
import matplotlib.pyplot as plot

imgWoman = cv2.imread("imgWoman.jpg", cv2.IMREAD_GRAYSCALE)


sizesOfKernal = [3, 5, 7]
valuesOfSigma = [1.0, 2.0]  

f,a = plot.subplots(len(sizesOfKernal), 4)

rowNumber=1
columnNumber=1
a[0, 0].set_title("Mean")
a[0, 1].set_title("Median")
a[0, 2].set_title("Gaussian sigma 1.0")
a[0, 3].set_title("Guassian sigma 2.0")
f.text(0.05, 0.75, "3x3", fontsize=15)
f.text(0.05, 0.50, "5x5", fontsize=15)
f.text(0.05, 0.25, "7x7", fontsize=15)

for sizeOfKernal in sizesOfKernal:
    
    imageFilterMean= cv2.blur(imgWoman, (sizeOfKernal, sizeOfKernal))

    
    medianFilt = cv2.medianBlur(imgWoman, sizeOfKernal)

    
    imageFilterGaussianSigma1 = cv2.GaussianBlur(imgWoman, (sizeOfKernal, sizeOfKernal), valuesOfSigma[0])
    imageFilterGaussianSigma2 = cv2.GaussianBlur(imgWoman, (sizeOfKernal, sizeOfKernal), valuesOfSigma[1])
    columnNumber=1
    
    a[rowNumber-1, columnNumber-1].imshow(imageFilterMean, cmap="gray")
    
    columnNumber=2

    a[rowNumber-1, columnNumber-1].imshow(medianFilt, cmap="gray")
    columnNumber=3
    
     

    a[rowNumber-1, columnNumber-1].imshow(imageFilterGaussianSigma1, cmap="gray")
    
    columnNumber=4

    a[rowNumber-1, columnNumber-1].imshow(imageFilterGaussianSigma2, cmap="gray")
    
    rowNumber=rowNumber+1

plot.show()

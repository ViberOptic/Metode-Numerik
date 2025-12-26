import numpy as np
import matplotlib.pyplot as plt

def generate_synthetic_image(size=100):
    image = np.zeros((size, size))
    image[30:70, 30:70] = 1.0 
    return image

def compute_gradients_central_diff(image):
    rows, cols = image.shape
    
    Gx = np.zeros_like(image)
    Gy = np.zeros_like(image)
    
    for i in range(1, rows - 1):
        for j in range(1, cols - 1):
            Gx[i, j] = (image[i, j+1] - image[i, j-1]) / 2.0
            
            Gy[i, j] = (image[i+1, j] - image[i-1, j]) / 2.0
            
    return Gx, Gy

def main():
    print("Membuat citra sintetis...")
    img = generate_synthetic_image()
    
    print("Menghitung turunan numerik (gradien)...")
    gx, gy = compute_gradients_central_diff(img)
    
    gradient_magnitude = np.sqrt(gx**2 + gy**2)
    
    print("Menampilkan hasil...")
    plt.figure(figsize=(12, 4))
    
    plt.subplot(1, 4, 1)
    plt.imshow(img, cmap='gray')
    plt.title('Citra Asli f(x,y)')
    plt.axis('off')
    
    plt.subplot(1, 4, 2)
    plt.imshow(gx, cmap='gray')
    plt.title('Turunan Parsial X (Gx)')
    plt.axis('off')
    
    plt.subplot(1, 4, 3)
    plt.imshow(gy, cmap='gray')
    plt.title('Turunan Parsial Y (Gy)')
    plt.axis('off')
    
    plt.subplot(1, 4, 4)
    plt.imshow(gradient_magnitude, cmap='gray')
    plt.title('Magnitudo Gradien (Tepi)')
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()

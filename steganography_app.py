import cv2
import numpy as np
import os

def hide_data(cover_path, secret_path, output_path):
    cover = cv2.imread(cover_path)
    secret = cv2.imread(secret_path)
    
    if cover is None or secret is None:
        print("Error: Could not find images.")
        return

    secret = cv2.resize(secret, (cover.shape[1], cover.shape[0]))
    
    # 2-bit LSB Steganography
    stego_img = cv2.bitwise_and(cover, 0xFC) | (secret >> 6)
    cv2.imwrite(output_path, stego_img)
    print(f"Success! Stego image saved as {output_path}")

def extract_data(stego_path, output_path):
    stego = cv2.imread(stego_path)
    if stego is None:
        print("Error: Could not find stego image.")
        return

    # Extracting the 2 bits and shifting back
    extracted = (stego & 0x03) << 6
    cv2.imwrite(output_path, extracted)
    print(f"Success! Extracted image saved as {output_path}")

if __name__ == "__main__":
    print("--- Image Steganography App ---")
    choice = input("Type '1' to Hide or '2' to Extract: ")
    
    if choice == '1':
        c = input("Enter cover image name (e.g., cover.jpg): ")
        s = input("Enter secret image name (e.g., secret.jpg): ")
        hide_data(c, s, "stego_result.png")
    elif choice == '2':
        st = input("Enter stego image name (e.g., stego_result.png): ")
        extract_data(st, "extracted_secret.png")
#!/usr/bin/env python3
"""
Script to help download images for J Vet Clinic gallery
Run this script in your browser console or use it as a guide
"""

# Since Facebook blocks direct downloads, here's a helper script
# You can run this in your browser console when on the Facebook page

browser_script = """
// Run this in browser console on https://www.facebook.com/JVetClinicAndHotel/photos

// Get all image elements
const images = document.querySelectorAll('img');
const imageUrls = [];

images.forEach(img => {
    // Filter for actual photos (not icons or avatars)
    if (img.src && img.src.includes('scontent') && img.width > 100) {
        imageUrls.push(img.src);
    }
});

// Print unique URLs
const uniqueUrls = [...new Set(imageUrls)];
console.log('Found ' + uniqueUrls.length + ' images');
uniqueUrls.forEach((url, index) => {
    console.log(`Image ${index + 1}: ${url}`);
});

// To download, right-click each image on the page and save
"""

print("Facebook Image Download Instructions:")
print("=" * 50)
print("1. Open: https://www.facebook.com/JVetClinicAndHotel/photos")
print("2. Open browser Developer Tools (F12)")
print("3. Go to Console tab")
print("4. Paste and run this script:")
print()
print(browser_script)
print()
print("5. Right-click on each photo you want and 'Save Image As...'")
print("6. Save to: /assets/gallery/ folder")
print()
print("Recommended photos to download:")
print("- Clinic exterior/interior")
print("- Happy pets")
print("- Medical equipment")
print("- Pet hotel rooms")
print("- Grooming before/after")
print("- Team photos")
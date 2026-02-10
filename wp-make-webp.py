import os
import re
from PIL import Image

def convert_to_webp():
    # 1. Kullanıcıya sor
    is_wordpress = input("Bu bir WordPress yüklemeler (uploads) klasörü mü? (e/h): ").lower().strip()
    
    output_folder = "webp-dosyalar"
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    valid_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff')
    # WordPress boyut eklerini yakalamak için regex (örn: -150x150, -768x1024)
    wp_dimension_pattern = re.compile(r'-\d+x\d+$')

    converted_count = 0
    skipped_count = 0

    for filename in os.listdir('.'):
        if filename.lower().endswith(valid_extensions):
            name, ext = os.path.splitext(filename)
            
            # 2. Eğer WordPress ise boyutlu versiyonları filtrele
            if is_wordpress == 'e':
                if wp_dimension_pattern.search(name):
                    skipped_count += 1
                    continue # Bu dosyayı atla

            try:
                with Image.open(filename) as img:
                    if img.mode in ("RGBA", "P"):
                        img = img.convert("RGBA")
                    else:
                        img = img.convert("RGB")
                    
                    output_path = os.path.join(output_folder, f"{name}.webp")
                    img.save(output_path, "WEBP", quality=75)
                    converted_count += 1
                    print(f"Başarılı: {filename}")
            except Exception as e:
                print(f"Hata ({filename}): {e}")

    print(f"\nİşlem Tamamlandı!")
    print(f"Dönüştürülen: {converted_count}")
    if is_wordpress == 'e':
        print(f"Atlanan (WP Boyutları): {skipped_count}")
    print(f"Dosyalar '{output_folder}' klasörüne kaydedildi.")

if __name__ == "__main__":
    convert_to_webp()
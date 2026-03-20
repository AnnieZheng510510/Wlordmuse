from PIL import Image, ImageFilter
import numpy as np

def convert_to_line_art(image_path, output_path):
    img = Image.open(image_path).convert('RGB')
    img_array = np.array(img)
    
    # 转换为灰度图
    gray = np.mean(img_array, axis=2)
    
    # 使用简单的阈值方法
    # 将较亮的区域设为白色（背景），较暗的区域设为黑色（线条）
    threshold = 200  # 较高的阈值，只保留最亮的区域作为背景
    line_art = np.where(gray > threshold, 255, 0)  # 亮色->白，暗色->黑
    
    # 转换为PIL图像
    line_art_img = Image.fromarray(line_art.astype(np.uint8))
    
    # 转换为RGBA，设置透明背景
    line_art_rgba = line_art_img.convert('RGBA')
    data = line_art_rgba.getdata()
    
    new_data = []
    for item in data:
        # 如果像素接近白色，设为透明
        if item[0] > 250 and item[1] > 250 and item[2] > 250:
            new_data.append((255, 255, 255, 0))
        else:
            # 黑色线条
            new_data.append((0, 0, 0, 255))
    
    line_art_rgba.putdata(new_data)
    
    # 保存结果
    line_art_rgba.save(output_path)
    print(f'线稿已保存到: {output_path}')

if __name__ == '__main__':
    input_path = 'images/lion-coloring.png'
    output_path = 'images/lion-coloring-line.png'
    
    convert_to_line_art(input_path, output_path)
    print('处理完成！')
    print(f'线稿图片已保存到: {output_path}')
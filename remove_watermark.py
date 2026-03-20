from PIL import Image, ImageDraw
import numpy as np

def remove_watermark(input_path, output_path):
    # 打开图片
    img = Image.open(input_path).convert('RGB')
    img_array = np.array(img)
    height, width = img_array.shape[:2]
    
    print(f'Original image size: {width}x{height}')
    
    # 水印位置：右下角
    # 通常水印在右下角，我们取右下角区域
    watermark_x_start = width - 500  # 从右边500像素开始
    watermark_y_start = height - 300  # 从底部300像素开始
    
    # 提取水印区域周围的背景颜色
    # 取水印区域上方的颜色作为填充色
    background_region = img_array[watermark_y_start - 100:watermark_y_start, watermark_x_start:watermark_x_start + 300]
    avg_color = np.mean(background_region, axis=(0, 1)).astype(int)
    
    print(f'Background color: {avg_color}')
    
    # 创建一个新的图片数组
    result_array = img_array.copy()
    
    # 填充水印区域
    result_array[watermark_y_start:height, watermark_x_start:width] = avg_color
    
    # 转换回PIL图像
    result_img = Image.fromarray(result_array)
    
    # 保存结果
    result_img.save(output_path)
    print(f'Watermark removed and saved to: {output_path}')

if __name__ == '__main__':
    input_path = 'images/lion-coloring.png'
    output_path = 'images/lion-coloring.png'  # 直接覆盖原文件
    
    remove_watermark(input_path, output_path)
    print('Watermark removal completed!')

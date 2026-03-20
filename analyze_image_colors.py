from PIL import Image
import numpy as np

def analyze_image_colors(image_path):
    # 打开图片
    img = Image.open(image_path).convert('RGB')
    img_array = np.array(img)
    height, width = img_array.shape[:2]
    
    print(f'Image size: {width}x{height}')
    
    # 采样不同区域的颜色
    print('\n采样点颜色分析:')
    
    # 左上角（背景）
    top_left = img_array[50, 50]
    print(f'左上角（背景）: RGB={top_left}')
    
    # 狮头区域
    center = img_array[height//2, width//2]
    print(f'狮头中心: RGB={center}')
    
    # 狮头边缘
    lion_edge = img_array[height//2, width//3]
    print(f'狮头边缘: RGB={lion_edge}')
    
    # 右下角（可能的水印区域）
    bottom_right = img_array[height-50, width-50]
    print(f'右下角: RGB={bottom_right}')
    
    # 统计颜色分布
    print('\n颜色分布统计:')
    
    # 计算平均颜色
    avg_color = np.mean(img_array, axis=(0, 1)).astype(int)
    print(f'平均颜色: RGB={avg_color}')
    
    # 计算颜色范围
    min_color = np.min(img_array, axis=(0, 1))
    max_color = np.max(img_array, axis=(0, 1))
    print(f'颜色范围: 最小={min_color}, 最大={max_color}')
    
    # 统计接近白色的像素比例
    white_pixels = np.sum((img_array > 240).all(axis=2))
    total_pixels = height * width
    white_ratio = (white_pixels / total_pixels) * 100
    print(f'接近白色的像素比例: {white_ratio:.2f}%')
    
    # 检查狮头区域的颜色
    print('\n狮头区域颜色检查:')
    
    # 随机采样狮头区域的像素
    lion_region = img_array[height//3:2*height//3, width//4:3*width//4]
    lion_avg = np.mean(lion_region, axis=(0, 1)).astype(int)
    print(f'狮头区域平均颜色: RGB={lion_avg}')
    
    # 统计狮头区域中接近白色的像素
    lion_white = np.sum((lion_region > 240).all(axis=2))
    lion_total = lion_region.shape[0] * lion_region.shape[1]
    lion_white_ratio = (lion_white / lion_total) * 100
    print(f'狮头区域接近白色的像素比例: {lion_white_ratio:.2f}%')

if __name__ == '__main__':
    image_path = 'images/lion-coloring.png'
    analyze_image_colors(image_path)

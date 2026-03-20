App({
  onLaunch() {
    console.log('非遗体验小程序启动');
    
    // 初始化云开发环境（如果使用）
    if (wx.cloud) {
      wx.cloud.init({
        env: 'your-cloud-env-id',
        traceUser: true
      });
    }
    
    // 检查用户登录状态
    wx.checkSession({
      success: () => {
        console.log('用户会话有效');
      },
      fail: () => {
        console.log('用户会话失效，需要重新登录');
      }
    });
  },
  
  globalData: {
    userInfo: null,
    current非遗: '',
    works: [],
    selectedTemplate: null,
    chosenFaceTemplate: null,
    selectedFaceTemplate: null
  }
})
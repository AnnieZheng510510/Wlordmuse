App({
  onLaunch() {
    console.log('非遗体验小程序启动');
    
    // 初始化金币和任务状态
    const coins = wx.getStorageSync('user_coins') || 0;
    const completedTasks = wx.getStorageSync('completed_tasks') || [];
    const unlockedContinents = wx.getStorageSync('unlocked_continents') || ['asia'];
    const language = wx.getStorageSync('user_language') || 'zh';
    
    this.globalData.coins = coins;
    this.globalData.completedTasks = completedTasks;
    this.globalData.unlockedContinents = unlockedContinents;
    this.globalData.language = language;
    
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
  
  addCoins(amount) {
    this.globalData.coins += amount;
    wx.setStorageSync('user_coins', this.globalData.coins);
    console.log(`金币增加: ${amount}, 当前总数: ${this.globalData.coins}`);
  },

  unlockContinent(continentId, price) {
    if (this.globalData.coins >= price) {
      this.globalData.coins -= price;
      this.globalData.unlockedContinents.push(continentId);
      wx.setStorageSync('user_coins', this.globalData.coins);
      wx.setStorageSync('unlocked_continents', this.globalData.unlockedContinents);
      return { success: true };
    }
    return { success: false, message: '金币不足' };
  },

  setLanguage(lang) {
    this.globalData.language = lang;
    wx.setStorageSync('user_language', lang);
  },

  completeTask(taskId) {
    // 每次完成亚洲项目都获得 10 金币
    const asianTasks = ['flower', 'mask', 'lion'];
    const lang = this.globalData.language || 'zh';
    
    if (asianTasks.includes(taskId)) {
      this.addCoins(10);
      wx.showToast({
        title: lang === 'zh' ? '获得 10 金币！' : 'Earned 10 coins!',
        icon: 'success',
        duration: 2000
      });
    }

    // 记录任务完成状态（如果以后需要显示已完成标记）
    if (!this.globalData.completedTasks.includes(taskId)) {
      this.globalData.completedTasks.push(taskId);
      wx.setStorageSync('completed_tasks', this.globalData.completedTasks);
    }
  },

  globalData: {
    coins: 0,
    completedTasks: [],
    asianRewardClaimed: false,
    userInfo: null,
    current非遗: '',
    works: [],
    selectedTemplate: null,
    chosenFaceTemplate: null,
    selectedFaceTemplate: null,
    currentDialogues: null,
    dialogueTargetPage: '',
    dialogueBgImage: ''
  }
})
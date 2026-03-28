const app = getApp();

Component({
  data: {
    coins: 0
  },

  lifetimes: {
    attached() {
      this.updateCoins();
      // 设置定时器每秒检查一次金币变化（简单实现，也可以用事件发布订阅）
      this.timer = setInterval(() => {
        this.updateCoins();
      }, 1000);
    },
    detached() {
      if (this.timer) {
        clearInterval(this.timer);
      }
    }
  },

  pageLifetimes: {
    show() {
      this.updateCoins();
    }
  },

  methods: {
    updateCoins() {
      if (app.globalData.coins !== this.data.coins) {
        this.setData({
          coins: app.globalData.coins
        });
      }
    }
  }
});
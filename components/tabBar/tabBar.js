Component({
  data: {
    tabList: [
      {
        pagePath: "pages/navigator/navigator",
        text: "世界地图"
      },
      {
        pagePath: "pages/workshop/workshop",
        text: "数字工坊"
      },
      {
        pagePath: "pages/collection/collection",
        text: "我的宝库"
      }
    ],
    activeIndex: 0
  },

  lifetimes: {
    attached() {
      this.setActiveIndexByPath();
    }
  },

  methods: {
    setActiveIndexByPath() {
      const pages = getCurrentPages();
      const currentPage = pages[pages.length - 1];
      const currentPath = currentPage.route;
      
      const index = this.data.tabList.findIndex(item => {
        return item.pagePath === currentPath;
      });
      
      if (index !== -1) {
        this.setData({
          activeIndex: index
        });
      }
    },

    switchTab(e) {
      const index = e.currentTarget.dataset.index;
      const item = this.data.tabList[index];
      
      this.setData({
        activeIndex: index
      });
      
      wx.switchTab({
        url: `/${item.pagePath}`
      });
    }
  }
});

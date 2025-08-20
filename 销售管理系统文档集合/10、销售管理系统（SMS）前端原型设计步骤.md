# 销售管理系统（SMS）前端原型设计步骤

**文档版本**: 1.0  
**更新日期**: 2025-08-20  
**文档状态**: 正式发布

## 文档修订历史

| 版本 | 日期 | 修订人 | 修订描述 |
|------|------|--------|----------|
| 1.0 | 2025-08-20 | UI/UX设计师 | 创建前端原型设计步骤文档，定义设计流程和规范 |

## 目录

1. [设计概述](#1-设计概述)
2. [设计准备阶段](#2-设计准备阶段)
3. [信息架构设计](#3-信息架构设计)
4. [交互设计步骤](#4-交互设计步骤)
5. [视觉设计步骤](#5-视觉设计步骤)
6. [原型制作步骤](#6-原型制作步骤)
7. [设计验证步骤](#7-设计验证步骤)
8. [设计交付步骤](#8-设计交付步骤)

## 1. 设计概述

### 1.1 设计目标

销售管理系统前端原型设计旨在创建一个直观、高效、易用的移动端H5应用界面，为经销商管理人员和高层提供优质的数据查看和分析体验。

### 1.2 设计原则

#### 用户体验原则
- **移动优先**: 专为移动设备设计，优化触摸交互
- **简洁直观**: 界面简洁清晰，信息层次分明
- **高效操作**: 减少操作步骤，提高使用效率
- **一致性**: 保持界面元素和交互的一致性
- **可访问性**: 考虑不同用户群体的使用需求

#### 视觉设计原则
- **现代化**: 采用现代化的设计语言和视觉风格
- **专业性**: 体现企业级应用的专业感
- **品牌化**: 融入企业品牌元素和色彩
- **响应式**: 适配不同屏幕尺寸和分辨率
- **性能优化**: 考虑加载速度和渲染性能

### 1.3 设计工具

#### 主要工具
- **Figma**: 主要设计工具，用于界面设计和原型制作
- **Sketch**: 备选设计工具，用于图标和组件设计
- **Adobe XD**: 交互原型制作
- **Principle**: 动效设计
- **Zeplin**: 设计标注和开发协作

#### 辅助工具
- **Unsplash**: 高质量图片素材
- **Iconfont**: 图标资源
- **ColorHunt**: 配色方案参考
- **Google Fonts**: 字体资源

## 2. 设计准备阶段

### 2.1 需求分析

#### 步骤1: 用户研究
```markdown
# 用户画像分析

## 主要用户群体
1. **经销商管理人员**
   - 年龄: 30-45岁
   - 职位: 销售经理、区域经理
   - 使用场景: 日常销售数据查看、团队管理
   - 技术水平: 中等
   - 使用频率: 每日多次

2. **管理高层/老板**
   - 年龄: 40-60岁
   - 职位: 总经理、董事长
   - 使用场景: 决策支持、业绩汇报
   - 技术水平: 初级到中等
   - 使用频率: 每日1-2次

## 用户需求优先级
1. **核心需求**: 销售数据查看、员工绩效分析
2. **重要需求**: 目标管理、数据筛选
3. **一般需求**: 数据导出、大屏投屏
4. **扩展需求**: 个性化设置、数据预警
```

#### 步骤2: 竞品分析
```markdown
# 竞品分析报告

## 分析对象
1. **钉钉工作台**: 企业级移动应用参考
2. **企业微信**: 企业通讯和协作应用
3. **Tableau Mobile**: 数据可视化移动应用
4. **Power BI Mobile**: 商业智能移动应用

## 分析维度
- 界面布局和信息架构
- 交互方式和操作流程
- 视觉设计和品牌表达
- 功能特色和创新点
- 用户体验优缺点

## 设计启发
- 卡片式布局提升信息可读性
- 底部导航提供快速切换
- 数据可视化增强理解效果
- 手势操作提升交互体验
```

### 2.2 技术约束分析

#### 移动端适配要求
```css
/* 屏幕尺寸适配 */
@media (max-width: 320px) { /* iPhone SE */ }
@media (max-width: 375px) { /* iPhone 6/7/8 */ }
@media (max-width: 414px) { /* iPhone 6/7/8 Plus */ }
@media (max-width: 768px) { /* iPad */ }

/* 触摸区域最小尺寸 */
.touch-target {
  min-height: 44px; /* iOS推荐 */
  min-width: 44px;
}

/* 安全区域适配 */
.safe-area {
  padding-top: env(safe-area-inset-top);
  padding-bottom: env(safe-area-inset-bottom);
}
```

#### 性能约束考虑
- 图片资源优化：使用WebP格式，压缩比例
- 字体加载：使用系统字体，减少自定义字体
- 动画效果：使用CSS3动画，避免复杂JS动画
- 组件懒加载：大列表使用虚拟滚动

### 2.3 设计规范制定

#### 色彩规范
```scss
// 主色调
$primary-color: #007aff;      // 主品牌色
$primary-light: #4da6ff;     // 主色调亮色
$primary-dark: #0056cc;      // 主色调暗色

// 辅助色
$success-color: #28a745;     // 成功色
$warning-color: #ffc107;     // 警告色
$error-color: #dc3545;       // 错误色
$info-color: #17a2b8;        // 信息色

// 中性色
$text-primary: #333333;      // 主要文字
$text-secondary: #666666;    // 次要文字
$text-placeholder: #999999;  // 占位文字
$border-color: #e5e5e5;      // 边框色
$background-color: #f8f9fa;  // 背景色
```

#### 字体规范
```scss
// 字体大小
$font-size-xs: 10px;         // 极小字体
$font-size-sm: 12px;         // 小字体
$font-size-base: 14px;       // 基础字体
$font-size-lg: 16px;         // 大字体
$font-size-xl: 18px;         // 超大字体
$font-size-xxl: 20px;        // 标题字体

// 字体粗细
$font-weight-light: 300;     // 细体
$font-weight-normal: 400;    // 常规
$font-weight-medium: 500;    // 中等
$font-weight-bold: 600;      // 粗体

// 行高
$line-height-tight: 1.2;     // 紧凑行高
$line-height-normal: 1.4;    // 正常行高
$line-height-loose: 1.6;     // 宽松行高
```

#### 间距规范
```scss
// 间距系统 (8px基准)
$spacing-xs: 4px;            // 极小间距
$spacing-sm: 8px;            // 小间距
$spacing-md: 16px;           // 中等间距
$spacing-lg: 24px;           // 大间距
$spacing-xl: 32px;           // 超大间距
$spacing-xxl: 48px;          // 极大间距

// 组件间距
$component-padding: 16px;     // 组件内边距
$component-margin: 16px;      // 组件外边距
$section-spacing: 24px;       // 区块间距
```

## 3. 信息架构设计

### 3.1 功能结构梳理

#### 步骤1: 功能模块分析
```mermaid
graph TD
    A[销售管理系统] --> B[综合首页]
    A --> C[员工月报]
    A --> D[目标管理]
    A --> E[电视大屏]
    A --> F[个人中心]
    
    B --> B1[数据汇总]
    B --> B2[快速入口]
    B --> B3[目标进度]
    
    C --> C1[业绩统计]
    C --> C2[员工排名]
    C --> C3[部门对比]
    
    D --> D1[目标列表]
    D --> D2[进度跟踪]
    D --> D3[绩效分析]
    
    E --> E1[扫码连接]
    E --> E2[数据展示]
    E --> E3[投屏控制]
```

#### 步骤2: 信息层级设计
```markdown
# 信息架构层级

## 一级导航 (底部Tab)
1. 首页 - 综合数据概览
2. 报表 - 详细数据分析
3. 目标 - 目标管理和跟踪
4. 我的 - 个人设置和功能

## 二级页面
### 首页模块
- 销售数据汇总
- 快速功能入口
- 进行中的目标

### 报表模块
- 员工月报
- 部门报表
- 品牌分析
- 客户分析

### 目标模块
- 目标列表
- 目标详情
- 进度分析
- 绩效排名

### 我的模块
- 个人信息
- 系统设置
- 帮助中心
- 关于我们
```

### 3.2 页面流程设计

#### 用户操作流程图
```mermaid
sequenceDiagram
    participant U as 用户
    participant L as 登录页
    participant H as 首页
    participant R as 报表页
    participant T as 目标页
    
    U->>L: 输入账号密码
    L->>H: 登录成功，跳转首页
    H->>H: 查看数据汇总
    U->>R: 点击员工月报
    R->>R: 查看详细数据
    U->>T: 切换到目标页
    T->>T: 查看目标进度
    U->>H: 返回首页
```

#### 页面跳转关系
```markdown
# 页面跳转关系图

登录页 → 首页
├── 首页 ↔ 员工月报
├── 首页 ↔ 目标管理  
├── 首页 → 电视大屏
└── 首页 ↔ 个人中心

员工月报
├── → 员工详情页
├── → 部门详情页
└── → 数据筛选页

目标管理
├── → 目标详情页
├── → 创建目标页
└── → 绩效分析页
```

## 4. 交互设计步骤

### 4.1 交互模式定义

#### 步骤1: 导航模式设计
```markdown
# 导航设计规范

## 主导航 - 底部Tab导航
- 位置: 屏幕底部固定
- 数量: 4个主要功能模块
- 样式: 图标+文字，选中状态高亮
- 交互: 点击切换，支持手势滑动

## 二级导航 - 顶部导航栏
- 位置: 页面顶部
- 内容: 页面标题、返回按钮、功能按钮
- 样式: 简洁风格，与主题色保持一致
- 交互: 返回上级页面，触发页面功能

## 三级导航 - 页面内导航
- 形式: Tab切换、筛选器、分段控制器
- 位置: 根据内容布局灵活放置
- 交互: 平滑切换，保持状态
```

#### 步骤2: 手势交互设计
```javascript
// 手势交互规范
const gestureRules = {
  // 滑动手势
  swipe: {
    left: '切换到下一个Tab',
    right: '切换到上一个Tab',
    up: '上拉刷新数据',
    down: '下拉返回顶部'
  },
  
  // 点击手势
  tap: {
    single: '选择/确认操作',
    double: '快速操作（如点赞）',
    long: '显示上下文菜单'
  },
  
  // 缩放手势
  pinch: {
    in: '缩小图表/图片',
    out: '放大图表/图片'
  }
}
```

### 4.2 交互状态设计

#### 加载状态设计
```vue
<!-- 加载状态组件 -->
<template>
  <div class="loading-states">
    <!-- 初始加载 -->
    <div class="skeleton-loading" v-if="isInitialLoading">
      <div class="skeleton-card" v-for="n in 4" :key="n">
        <div class="skeleton-title"></div>
        <div class="skeleton-content"></div>
      </div>
    </div>
    
    <!-- 刷新加载 -->
    <van-pull-refresh v-model="isRefreshing" @refresh="onRefresh">
      <div class="content">
        <!-- 内容区域 -->
      </div>
    </van-pull-refresh>
    
    <!-- 加载更多 -->
    <van-list v-model="loading" @load="onLoad">
      <div class="list-item" v-for="item in list" :key="item.id">
        <!-- 列表项 -->
      </div>
    </van-list>
  </div>
</template>
```

#### 错误状态设计
```vue
<!-- 错误状态组件 -->
<template>
  <div class="error-states">
    <!-- 网络错误 -->
    <div class="error-page" v-if="errorType === 'network'">
      <img src="/images/network-error.svg" alt="网络错误">
      <h3>网络连接失败</h3>
      <p>请检查网络设置后重试</p>
      <van-button type="primary" @click="retry">重新加载</van-button>
    </div>
    
    <!-- 数据为空 -->
    <div class="empty-page" v-if="errorType === 'empty'">
      <img src="/images/empty-data.svg" alt="暂无数据">
      <h3>暂无数据</h3>
      <p>当前时间段内没有相关数据</p>
      <van-button type="primary" @click="changeFilter">调整筛选条件</van-button>
    </div>
    
    <!-- 权限错误 -->
    <div class="permission-error" v-if="errorType === 'permission'">
      <img src="/images/permission-error.svg" alt="权限不足">
      <h3>权限不足</h3>
      <p>您没有访问此页面的权限</p>
      <van-button type="primary" @click="goBack">返回上页</van-button>
    </div>
  </div>
</template>
```

### 4.3 反馈机制设计

#### 操作反馈规范
```typescript
// 反馈机制配置
export const feedbackConfig = {
  // 成功反馈
  success: {
    toast: {
      duration: 2000,
      message: '操作成功',
      icon: 'success'
    },
    vibration: 50 // 震动反馈
  },
  
  // 错误反馈
  error: {
    toast: {
      duration: 3000,
      message: '操作失败，请重试',
      icon: 'fail'
    },
    vibration: 100
  },
  
  // 警告反馈
  warning: {
    dialog: {
      title: '确认操作',
      message: '此操作不可撤销，确定继续吗？',
      confirmButtonText: '确定',
      cancelButtonText: '取消'
    }
  }
}
```

## 5. 视觉设计步骤

### 5.1 视觉风格定义

#### 步骤1: 设计语言制定
```markdown
# 视觉设计语言

## 设计关键词
- 专业 (Professional)
- 现代 (Modern)  
- 简洁 (Clean)
- 高效 (Efficient)
- 可信 (Trustworthy)

## 视觉特征
- 扁平化设计风格
- 圆角矩形元素
- 卡片式信息布局
- 渐变色彩运用
- 微妙阴影效果

## 品牌元素
- 企业Logo规范使用
- 品牌色彩系统应用
- 统一的图标风格
- 一致的字体规范
```

#### 步骤2: 组件库设计
```scss
// 按钮组件样式
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 12px 24px;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
  
  &--primary {
    background: linear-gradient(135deg, #007aff 0%, #4da6ff 100%);
    color: white;
    border: none;
    
    &:hover {
      transform: translateY(-1px);
      box-shadow: 0 4px 12px rgba(0, 122, 255, 0.3);
    }
  }
  
  &--secondary {
    background: white;
    color: #007aff;
    border: 1px solid #007aff;
    
    &:hover {
      background: #f0f8ff;
    }
  }
}

// 卡片组件样式
.card {
  background: white;
  border-radius: 12px;
  padding: 16px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  
  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.12);
  }
  
  &__header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
  }
  
  &__title {
    font-size: 16px;
    font-weight: 600;
    color: #333;
  }
  
  &__content {
    color: #666;
    line-height: 1.5;
  }
}
```

### 5.2 图标系统设计

#### 图标设计规范
```markdown
# 图标设计规范

## 设计原则
- 统一的设计风格：线性图标风格
- 一致的视觉重量：2px线宽
- 标准的尺寸规格：24x24px基准
- 清晰的识别性：简洁明了的造型

## 图标分类
### 功能图标
- 首页：home
- 报表：chart-bar
- 目标：target
- 设置：settings
- 搜索：search
- 筛选：filter

### 状态图标
- 成功：check-circle
- 警告：warning-circle
- 错误：error-circle
- 信息：info-circle
- 加载：loading

### 操作图标
- 添加：plus
- 删除：trash
- 编辑：edit
- 分享：share
- 下载：download
- 刷新：refresh
```

#### 图标制作流程
```markdown
# 图标制作步骤

1. **草图绘制**
   - 手绘基本造型
   - 确定设计方向
   - 多方案对比

2. **矢量制作**
   - 使用Sketch/Figma制作
   - 保持像素对齐
   - 统一线宽和圆角

3. **尺寸适配**
   - 制作多种尺寸：16px, 20px, 24px, 32px
   - 确保小尺寸清晰度
   - 调整视觉重量

4. **格式导出**
   - SVG格式：用于Web
   - PNG格式：用于备用
   - 图标字体：批量使用
```

### 5.3 数据可视化设计

#### 图表设计规范
```javascript
// 图表配色方案
export const chartColors = {
  primary: ['#007aff', '#4da6ff', '#80c7ff', '#b3e0ff'],
  success: ['#28a745', '#5cb85c', '#8bc34a', '#cddc39'],
  warning: ['#ffc107', '#ffca28', '#ffd54f', '#ffe082'],
  error: ['#dc3545', '#e57373', '#ef5350', '#f44336'],
  
  // 渐变色
  gradients: {
    blue: 'linear-gradient(135deg, #007aff 0%, #4da6ff 100%)',
    green: 'linear-gradient(135deg, #28a745 0%, #5cb85c 100%)',
    orange: 'linear-gradient(135deg, #ffc107 0%, #ffca28 100%)'
  }
}

// 图表配置模板
export const chartConfig = {
  // 柱状图配置
  bar: {
    responsive: true,
    plugins: {
      legend: {
        position: 'top',
        labels: {
          usePointStyle: true,
          padding: 20
        }
      }
    },
    scales: {
      y: {
        beginAtZero: true,
        grid: {
          color: '#f0f0f0'
        }
      },
      x: {
        grid: {
          display: false
        }
      }
    }
  },
  
  // 饼图配置
  pie: {
    responsive: true,
    plugins: {
      legend: {
        position: 'bottom',
        labels: {
          padding: 20,
          usePointStyle: true
        }
      }
    }
  }
}
```

## 6. 原型制作步骤

### 6.1 低保真原型

#### 步骤1: 线框图绘制
```markdown
# 线框图制作清单

## 核心页面线框图
- [ ] 登录页面
- [ ] 首页布局
- [ ] 员工月报页面
- [ ] 目标管理页面
- [ ] 个人中心页面

## 关键流程线框图
- [ ] 用户登录流程
- [ ] 数据查看流程
- [ ] 筛选操作流程
- [ ] 目标管理流程

## 组件线框图
- [ ] 导航组件
- [ ] 卡片组件
- [ ] 表格组件
- [ ] 图表组件
- [ ] 表单组件
```

#### 步骤2: 信息架构验证
```markdown
# 信息架构验证要点

## 导航结构验证
- 主导航是否清晰易懂
- 页面层级是否合理
- 返回路径是否明确

## 内容布局验证
- 信息优先级是否正确
- 内容分组是否合理
- 页面密度是否适中

## 操作流程验证
- 操作步骤是否简化
- 关键功能是否突出
- 错误处理是否完善
```

### 6.2 高保真原型

#### 步骤1: 视觉设计应用
```figma
# Figma设计文件结构

## 页面设计
├── 01_登录页面
│   ├── 默认状态
│   ├── 输入状态
│   ├── 加载状态
│   └── 错误状态
├── 02_首页
│   ├── 数据汇总区
│   ├── 快速入口区
│   ├── 目标进度区
│   └── 底部导航
├── 03_员工月报
│   ├── 筛选器
│   ├── 数据列表
│   ├── 图表展示
│   └── 操作按钮
└── 04_目标管理
    ├── 目标列表
    ├── 进度展示
    ├── 详情页面
    └── 编辑页面

## 组件库
├── 基础组件
│   ├── 按钮 (Button)
│   ├── 输入框 (Input)
│   ├── 卡片 (Card)
│   └── 标签 (Tag)
├── 业务组件
│   ├── 销售卡片 (SalesCard)
│   ├── 员工列表 (EmployeeList)
│   ├── 目标进度 (TargetProgress)
│   └── 数据图表 (DataChart)
└── 布局组件
    ├── 页面容器 (PageContainer)
    ├── 导航栏 (NavBar)
    ├── 底部导航 (TabBar)
    └── 侧边栏 (Sidebar)
```

#### 步骤2: 交互效果添加
```javascript
// 交互效果配置
export const animationConfig = {
  // 页面切换动画
  pageTransition: {
    enter: 'slideInRight',
    leave: 'slideOutLeft',
    duration: 300
  },
  
  // 组件动画
  component: {
    fadeIn: {
      from: { opacity: 0, transform: 'translateY(20px)' },
      to: { opacity: 1, transform: 'translateY(0)' },
      duration: 400
    },
    slideUp: {
      from: { transform: 'translateY(100%)' },
      to: { transform: 'translateY(0)' },
      duration: 300
    }
  },
  
  // 微交互动画
  microInteraction: {
    buttonHover: {
      transform: 'scale(1.05)',
      duration: 200
    },
    cardHover: {
      transform: 'translateY(-2px)',
      boxShadow: '0 4px 20px rgba(0,0,0,0.12)',
      duration: 300
    }
  }
}
```

### 6.3 交互原型

#### 原型制作工具配置
```markdown
# Figma原型配置

## 交互设置
- 触发器：点击 (On Click)
- 动作：导航到 (Navigate to)
- 目标：指定页面/覆盖层
- 动画：智能动画 (Smart Animate)
- 缓动：缓入缓出 (Ease In and Out)
- 持续时间：300ms

## 覆盖层设置
- 背景：半透明黑色 (rgba(0,0,0,0.5))
- 位置：居中对齐
- 动画：淡入淡出
- 关闭：点击外部区域

## 滚动设置
- 方向：垂直滚动
- 溢出：隐藏
- 滚动条：自动显示
- 弹性滚动：启用
```

## 7. 设计验证步骤

### 7.1 可用性测试

#### 测试计划制定
```markdown
# 可用性测试计划

## 测试目标
- 验证界面易用性
- 发现操作问题
- 优化用户体验

## 测试用户
- 目标用户群体：5-8人
- 用户背景：销售管理人员
- 技术水平：初级到中级
- 年龄范围：30-50岁

## 测试任务
1. 用户登录系统
2. 查看销售数据汇总
3. 筛选员工月报数据
4. 查看目标完成情况
5. 使用大屏投屏功能

## 测试指标
- 任务完成率 > 90%
- 任务完成时间 < 预期时间
- 错误率 < 10%
- 用户满意度 > 4.0/5.0
```

#### 测试执行流程
```markdown
# 测试执行步骤

## 准备阶段
1. 准备测试设备和环境
2. 制作原型演示版本
3. 准备测试任务清单
4. 设置录屏和记录工具

## 执行阶段
1. 介绍测试目的和流程
2. 让用户自由探索界面
3. 引导完成指定任务
4. 记录操作过程和问题
5. 收集用户反馈意见

## 分析阶段
1. 整理测试数据和录像
2. 分析用户行为模式
3. 识别主要问题点
4. 制定改进建议
5. 更新设计方案
```

### 7.2 专家评审

#### 评审维度
```markdown
# 设计评审检查清单

## 用户体验维度
- [ ] 界面布局是否清晰合理
- [ ] 操作流程是否简洁高效
- [ ] 信息层次是否分明
- [ ] 错误处理是否完善
- [ ] 反馈机制是否及时

## 视觉设计维度
- [ ] 视觉风格是否统一
- [ ] 色彩搭配是否和谐
- [ ] 字体使用是否规范
- [ ] 图标设计是否一致
- [ ] 间距比例是否协调

## 技术实现维度
- [ ] 设计是否符合技术约束
- [ ] 组件是否可复用
- [ ] 动效是否可实现
- [ ] 性能是否有考虑
- [ ] 兼容性是否满足要求

## 业务需求维度
- [ ] 功能是否完整覆盖
- [ ] 数据展示是否准确
- [ ] 权限控制是否合理
- [ ] 业务流程是否正确
- [ ] 扩展性是否考虑
```

### 7.3 迭代优化

#### 问题收集和分析
```markdown
# 问题分析模板

## 问题描述
- 问题类型：[功能/交互/视觉/性能]
- 严重程度：[高/中/低]
- 发现来源：[用户测试/专家评审/开发反馈]
- 影响范围：[全局/模块/页面/组件]

## 问题分析
- 根本原因：
- 影响评估：
- 解决方案：
- 优先级：

## 改进措施
- 设计调整：
- 实现方案：
- 验证方法：
- 完成时间：
```

## 8. 设计交付步骤

### 8.1 设计文档整理

#### 设计规范文档
```markdown
# 设计规范文档结构

## 01_设计概述
- 项目背景
- 设计目标
- 设计原则
- 用户画像

## 02_视觉规范
- 色彩系统
- 字体规范
- 图标库
- 组件库
- 布局规范

## 03_交互规范
- 导航模式
- 手势交互
- 状态反馈
- 动效规范
- 错误处理

## 04_页面设计
- 页面结构
- 功能说明
- 交互流程
- 状态变化
- 响应式适配

## 05_组件文档
- 组件清单
- 使用规范
- 参数说明
- 示例代码
- 注意事项
```

### 8.2 开发协作

#### 设计标注规范
```css
/* 标注信息示例 */
.sales-card {
  /* 尺寸标注 */
  width: 343px;           /* 卡片宽度 */
  height: 120px;          /* 卡片高度 */
  
  /* 间距标注 */
  margin: 16px;           /* 外边距 */
  padding: 16px;          /* 内边距 */
  
  /* 样式标注 */
  background: #FFFFFF;     /* 背景色 */
  border-radius: 12px;     /* 圆角 */
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08); /* 阴影 */
  
  /* 字体标注 */
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  font-size: 14px;         /* 字号 */
  font-weight: 500;        /* 字重 */
  line-height: 20px;       /* 行高 */
  color: #333333;          /* 字色 */
}
```

#### 切图资源准备
```markdown
# 切图资源清单

## 图标资源
- SVG格式：矢量图标，支持缩放
- PNG格式：位图图标，1x/2x/3x倍图
- 图标字体：批量使用的小图标

## 图片资源
- 背景图片：WebP/PNG格式
- 插画图片：SVG/PNG格式
- 占位图片：统一尺寸和样式

## 动效资源
- Lottie动画：JSON格式
- CSS动画：代码实现
- GIF动画：简单循环动画

## 命名规范
- 图标：icon_功能名称_状态.svg
- 图片：img_页面名称_用途.webp
- 动画：anim_动画名称.json
```

### 8.3 设计验收

#### 验收标准
```markdown
# 设计验收清单

## 设计完整性
- [ ] 所有页面设计完成
- [ ] 所有状态设计完成
- [ ] 所有组件设计完成
- [ ] 响应式适配完成
- [ ] 交互效果定义完成

## 设计质量
- [ ] 视觉风格统一
- [ ] 交互逻辑清晰
- [ ] 用户体验良好
- [ ] 技术实现可行
- [ ] 性能影响可控

## 文档完整性
- [ ] 设计规范文档
- [ ] 组件使用文档
- [ ] 交互说明文档
- [ ] 切图资源文件
- [ ] 标注文件完整

## 协作配合
- [ ] 开发团队确认可实现
- [ ] 产品团队确认需求满足
- [ ] 测试团队了解验收标准
- [ ] 项目经理确认进度符合
```

---

**文档结束**

> 📝 **说明**: 本文档详细定义了销售管理系统前端原型设计的完整流程，为设计团队提供系统化的设计指导。
> 
> 🔗 **相关文档**: 
> - [销售管理系统（SMS）前端原型的规则提示词](./11、销售管理系统（SMS）前端原型的规则提示词.md)
> - [销售管理系统 - 前端开发指南](./4、销售管理系统%20-%20前端开发指南%202.0.md)
> - [销售管理系统（SMS）PRD](./1、销售管理系统（SMS）PRD.md)

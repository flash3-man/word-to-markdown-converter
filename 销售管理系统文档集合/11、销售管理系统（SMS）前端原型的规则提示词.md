# 销售管理系统（SMS）前端原型的规则提示词

**文档版本**: 1.0  
**更新日期**: 2025-08-20  
**文档状态**: 正式发布

## 文档修订历史

| 版本 | 日期 | 修订人 | 修订描述 |
|------|------|--------|----------|
| 1.0 | 2025-08-20 | UI/UX设计师 | 创建前端原型规则提示词文档，定义设计规范和约束条件 |

## 目录

1. [设计规则总览](#1-设计规则总览)
2. [布局设计规则](#2-布局设计规则)
3. [组件设计规则](#3-组件设计规则)
4. [交互设计规则](#4-交互设计规则)
5. [视觉设计规则](#5-视觉设计规则)
6. [响应式设计规则](#6-响应式设计规则)
7. [可访问性规则](#7-可访问性规则)
8. [性能优化规则](#8-性能优化规则)

## 1. 设计规则总览

### 1.1 核心设计原则

#### 🎯 移动优先原则
```
✅ 必须遵循
- 所有设计以移动端为主，桌面端为辅
- 触摸区域最小44x44px（iOS标准）
- 单手操作友好，重要功能在拇指可达区域
- 考虑不同手机屏幕尺寸适配

❌ 禁止行为
- 直接从桌面端设计缩放到移动端
- 触摸区域小于44px
- 重要操作放在屏幕顶部难以触达区域
- 忽略横屏模式的适配
```

#### 🎨 一致性原则
```
✅ 必须遵循
- 使用统一的设计语言和视觉风格
- 相同功能使用相同的交互模式
- 保持色彩、字体、间距的一致性
- 图标风格和大小保持统一

❌ 禁止行为
- 同一功能在不同页面使用不同样式
- 随意改变既定的设计规范
- 混用不同风格的图标
- 不一致的交互反馈
```

#### ⚡ 简洁高效原则
```
✅ 必须遵循
- 界面信息层次清晰，避免信息过载
- 操作流程简化，减少用户认知负担
- 关键信息突出显示，次要信息弱化
- 提供快捷操作和批量操作功能

❌ 禁止行为
- 在单个页面展示过多信息
- 复杂的多层级导航结构
- 隐藏重要功能入口
- 冗余的操作步骤
```

### 1.2 设计约束条件

#### 📱 技术约束
```
平台限制：
- 基于H5技术开发，需考虑WebView兼容性
- 支持iOS Safari和Android Chrome
- 避免使用过新的CSS特性
- 考虑低端设备的性能限制

性能约束：
- 页面加载时间不超过3秒
- 图片资源总大小控制在合理范围
- 动画效果流畅，避免卡顿
- 内存占用控制在合理范围
```

#### 🎯 业务约束
```
功能范围：
- 专注于销售数据展示和分析
- 不包含数据录入和编辑功能
- 主要服务于查看和决策场景
- 支持多租户数据隔离

用户群体：
- 主要用户为销售管理人员和高层
- 年龄段30-60岁，技术接受度中等
- 使用频率高，对效率要求高
- 对数据准确性和实时性要求高
```

## 2. 布局设计规则

### 2.1 页面布局规范

#### 📐 布局结构规则
```css
/* 页面基础结构 */
.page-container {
  /* ✅ 必须：使用安全区域适配 */
  padding-top: env(safe-area-inset-top);
  padding-bottom: env(safe-area-inset-bottom);
  
  /* ✅ 必须：最小高度100vh */
  min-height: 100vh;
  
  /* ✅ 必须：使用Flex布局 */
  display: flex;
  flex-direction: column;
}

.page-header {
  /* ✅ 必须：固定高度44px */
  height: 44px;
  
  /* ✅ 必须：使用主题色背景 */
  background: #007aff;
  
  /* ❌ 禁止：使用绝对定位 */
  /* position: absolute; */
}

.page-content {
  /* ✅ 必须：占据剩余空间 */
  flex: 1;
  
  /* ✅ 必须：内容区域内边距16px */
  padding: 16px;
  
  /* ✅ 必须：背景色使用浅灰色 */
  background: #f8f9fa;
}

.page-footer {
  /* ✅ 必须：底部导航高度50px */
  height: 50px;
  
  /* ✅ 必须：使用白色背景 */
  background: white;
  
  /* ✅ 必须：添加顶部边框 */
  border-top: 1px solid #e5e5e5;
}
```

#### 🔲 网格系统规则
```scss
// ✅ 必须：使用8px基准网格系统
$grid-base: 8px;

// 间距规范
$spacing-xs: $grid-base * 0.5;    // 4px
$spacing-sm: $grid-base * 1;      // 8px
$spacing-md: $grid-base * 2;      // 16px
$spacing-lg: $grid-base * 3;      // 24px
$spacing-xl: $grid-base * 4;      // 32px

// ✅ 必须：组件间距使用规范值
.component-spacing {
  margin-bottom: $spacing-md;     // 16px
  
  /* ❌ 禁止：使用非规范间距值 */
  /* margin-bottom: 15px; */
  /* margin-bottom: 18px; */
}

// ✅ 必须：内容区域使用栅格布局
.grid-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: $spacing-md;
  
  /* ❌ 禁止：使用固定宽度 */
  /* grid-template-columns: 300px 300px; */
}
```

### 2.2 信息层次规则

#### 📊 信息优先级规则
```html
<!-- ✅ 正确：清晰的信息层次 -->
<div class="dashboard-card">
  <!-- 主要信息：大字号，高对比度 -->
  <h2 class="card-title">本月销售额</h2>
  <div class="card-value primary">¥1,234,567</div>
  
  <!-- 次要信息：中等字号，中等对比度 -->
  <div class="card-subtitle">较上月增长</div>
  <div class="card-trend positive">+15.6%</div>
  
  <!-- 辅助信息：小字号，低对比度 -->
  <div class="card-meta">更新时间：2025-08-20 10:30</div>
</div>

<!-- ❌ 错误：信息层次不清晰 -->
<div class="dashboard-card">
  <div class="text-same-size">本月销售额</div>
  <div class="text-same-size">¥1,234,567</div>
  <div class="text-same-size">较上月增长</div>
  <div class="text-same-size">+15.6%</div>
  <div class="text-same-size">更新时间：2025-08-20 10:30</div>
</div>
```

#### 🎯 视觉焦点规则
```css
/* ✅ 必须：使用视觉权重引导用户注意力 */
.primary-action {
  background: #007aff;
  color: white;
  font-weight: 600;
  font-size: 16px;
  padding: 12px 24px;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 122, 255, 0.3);
}

.secondary-action {
  background: transparent;
  color: #007aff;
  font-weight: 500;
  font-size: 14px;
  padding: 8px 16px;
  border: 1px solid #007aff;
  border-radius: 6px;
}

/* ❌ 禁止：所有按钮使用相同样式 */
.all-buttons-same {
  background: #007aff;
  color: white;
  font-size: 14px;
  padding: 10px 20px;
}
```

## 3. 组件设计规则

### 3.1 基础组件规范

#### 🔘 按钮组件规则
```vue
<!-- ✅ 正确：按钮组件规范使用 -->
<template>
  <button 
    :class="buttonClass" 
    :disabled="disabled"
    @click="handleClick"
  >
    <van-icon :name="icon" v-if="icon" />
    <span>{{ text }}</span>
  </button>
</template>

<script setup lang="ts">
interface Props {
  type?: 'primary' | 'secondary' | 'text'
  size?: 'small' | 'medium' | 'large'
  icon?: string
  text: string
  disabled?: boolean
}

// ✅ 必须：按钮最小触摸区域44x44px
// ✅ 必须：提供loading状态
// ✅ 必须：支持禁用状态
// ❌ 禁止：按钮文字过长导致换行
// ❌ 禁止：在按钮上放置复杂内容
</script>

<style lang="scss" scoped>
.btn {
  min-height: 44px;
  min-width: 44px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  border: none;
  border-radius: 8px;
  font-weight: 500;
  transition: all 0.3s ease;
  cursor: pointer;
  
  &:disabled {
    opacity: 0.5;
    cursor: not-allowed;
  }
  
  &--primary {
    background: #007aff;
    color: white;
    
    &:hover:not(:disabled) {
      background: #0056cc;
    }
  }
  
  &--secondary {
    background: white;
    color: #007aff;
    border: 1px solid #007aff;
    
    &:hover:not(:disabled) {
      background: #f0f8ff;
    }
  }
}
</style>
```

#### 📋 卡片组件规则
```vue
<!-- ✅ 正确：卡片组件规范 -->
<template>
  <div class="card" :class="cardClass">
    <div class="card__header" v-if="$slots.header">
      <slot name="header"></slot>
    </div>
    
    <div class="card__content">
      <slot></slot>
    </div>
    
    <div class="card__footer" v-if="$slots.footer">
      <slot name="footer"></slot>
    </div>
  </div>
</template>

<style lang="scss" scoped>
.card {
  /* ✅ 必须：使用白色背景 */
  background: white;
  
  /* ✅ 必须：圆角8-12px */
  border-radius: 12px;
  
  /* ✅ 必须：使用微妙阴影 */
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
  
  /* ✅ 必须：内边距16px */
  padding: 16px;
  
  /* ✅ 必须：添加hover效果 */
  transition: all 0.3s ease;
  
  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.12);
  }
  
  /* ❌ 禁止：使用过重的阴影 */
  /* box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5); */
  
  /* ❌ 禁止：使用过大的圆角 */
  /* border-radius: 50px; */
}
</style>
```

### 3.2 业务组件规范

#### 📊 数据展示组件规则
```vue
<!-- ✅ 正确：销售数据卡片 -->
<template>
  <div class="sales-card">
    <div class="sales-card__header">
      <h3 class="sales-card__title">{{ title }}</h3>
      <span class="sales-card__indicator" v-if="indicatorId">
        [{{ indicatorId }}]
      </span>
    </div>
    
    <div class="sales-card__content">
      <!-- ✅ 必须：数据使用大字号突出显示 -->
      <div class="sales-card__value">{{ formattedValue }}</div>
      
      <!-- ✅ 必须：趋势信息使用颜色区分 -->
      <div class="sales-card__trend" :class="trendClass">
        <van-icon :name="trendIcon" />
        <span>{{ trendText }}</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
// ✅ 必须：提供指标ID显示
// ✅ 必须：数值格式化显示
// ✅ 必须：趋势方向可视化
// ❌ 禁止：显示原始数值
// ❌ 禁止：缺少单位说明
</script>

<style lang="scss" scoped>
.sales-card {
  &__title {
    /* ✅ 必须：标题使用中等字号 */
    font-size: 14px;
    color: #666;
    margin: 0;
  }
  
  &__value {
    /* ✅ 必须：数值使用大字号 */
    font-size: 24px;
    font-weight: bold;
    color: #333;
    margin: 8px 0;
  }
  
  &__trend {
    font-size: 12px;
    display: flex;
    align-items: center;
    gap: 4px;
    
    /* ✅ 必须：使用语义化颜色 */
    &--up { color: #f56c6c; }
    &--down { color: #67c23a; }
    &--stable { color: #909399; }
  }
  
  &__indicator {
    /* ✅ 必须：指标ID使用小标签样式 */
    font-size: 10px;
    color: #007aff;
    background: #f0f8ff;
    padding: 2px 6px;
    border-radius: 4px;
  }
}
</style>
```

## 4. 交互设计规则

### 4.1 导航交互规则

#### 🧭 导航模式规范
```typescript
// ✅ 必须：使用标准导航模式
export const navigationRules = {
  // 主导航：底部Tab导航
  mainNavigation: {
    position: 'bottom',
    itemCount: 4, // 不超过5个
    activeState: 'highlighted',
    
    // ✅ 必须：提供图标和文字
    items: [
      { icon: 'home', text: '首页', route: '/dashboard' },
      { icon: 'chart', text: '报表', route: '/reports' },
      { icon: 'target', text: '目标', route: '/targets' },
      { icon: 'user', text: '我的', route: '/profile' }
    ]
  },
  
  // ❌ 禁止：使用侧边栏导航（移动端不友好）
  // ❌ 禁止：超过5个主导航项
  // ❌ 禁止：只有图标没有文字说明
}

// ✅ 必须：提供面包屑导航
export const breadcrumbRules = {
  maxLevels: 3, // 最多3级
  showOnMobile: true,
  separator: '/',
  
  // ✅ 必须：支持点击返回上级
  clickable: true,
  
  // ❌ 禁止：面包屑层级过深
  // ❌ 禁止：在移动端隐藏面包屑
}
```

#### 🔄 页面切换规则
```css
/* ✅ 必须：使用平滑的页面切换动画 */
.page-transition-enter-active,
.page-transition-leave-active {
  transition: all 0.3s ease;
}

.page-transition-enter-from {
  transform: translateX(100%);
  opacity: 0;
}

.page-transition-leave-to {
  transform: translateX(-100%);
  opacity: 0;
}

/* ❌ 禁止：使用过长的动画时间 */
/* transition: all 1s ease; */

/* ❌ 禁止：使用复杂的3D变换 */
/* transform: rotateY(90deg) scale(0.5); */
```

### 4.2 手势交互规则

#### 👆 触摸交互规范
```typescript
// ✅ 必须：支持标准手势操作
export const gestureRules = {
  // 点击手势
  tap: {
    // ✅ 必须：提供点击反馈
    feedback: 'visual', // 视觉反馈
    haptic: true,       // 触觉反馈
    
    // ✅ 必须：防止误触
    debounce: 300,      // 300ms防抖
    
    // ❌ 禁止：双击操作（容易误触）
    doubleTap: false
  },
  
  // 滑动手势
  swipe: {
    // ✅ 必须：支持左右滑动切换Tab
    horizontal: {
      enabled: true,
      threshold: 50,    // 50px触发阈值
      velocity: 0.3     // 速度阈值
    },
    
    // ✅ 必须：支持下拉刷新
    vertical: {
      pullToRefresh: true,
      threshold: 60,
      
      // ❌ 禁止：上拉无限加载（性能问题）
      infiniteScroll: false
    }
  },
  
  // 长按手势
  longPress: {
    // ✅ 必须：用于显示上下文菜单
    duration: 500,      // 500ms触发
    feedback: 'haptic', // 触觉反馈
    
    // ❌ 禁止：长按删除（容易误操作）
    deleteAction: false
  }
}
```

### 4.3 反馈机制规则

#### 💬 用户反馈规范
```typescript
// ✅ 必须：提供及时的操作反馈
export const feedbackRules = {
  // 成功反馈
  success: {
    type: 'toast',
    duration: 2000,
    message: '操作成功',
    icon: 'check-circle',
    color: '#28a745'
  },
  
  // 错误反馈
  error: {
    type: 'toast',
    duration: 3000,
    message: '操作失败，请重试',
    icon: 'error-circle',
    color: '#dc3545',
    
    // ✅ 必须：提供重试机制
    retryButton: true
  },
  
  // 加载反馈
  loading: {
    type: 'spinner',
    message: '加载中...',
    overlay: true,
    
    // ✅ 必须：超时处理
    timeout: 10000,
    
    // ❌ 禁止：无限加载
    infinite: false
  },
  
  // 确认反馈
  confirmation: {
    type: 'dialog',
    title: '确认操作',
    message: '此操作不可撤销，确定继续吗？',
    confirmText: '确定',
    cancelText: '取消',
    
    // ✅ 必须：危险操作使用红色确认按钮
    dangerousAction: {
      confirmColor: '#dc3545'
    }
  }
}

// ❌ 禁止的反馈行为
const forbiddenFeedback = {
  // 禁止：无反馈的操作
  silentOperation: false,
  
  // 禁止：过于频繁的提示
  excessiveToasts: false,
  
  // 禁止：模糊的错误信息
  vagueErrorMessage: false,
  
  // 禁止：阻塞式的加载
  blockingLoader: false
}
```

## 5. 视觉设计规则

### 5.1 色彩使用规则

#### 🎨 色彩系统规范
```scss
// ✅ 必须：使用统一的色彩系统
$colors: (
  // 主色调
  primary: #007aff,
  primary-light: #4da6ff,
  primary-dark: #0056cc,
  
  // 功能色
  success: #28a745,
  warning: #ffc107,
  error: #dc3545,
  info: #17a2b8,
  
  // 中性色
  text-primary: #333333,
  text-secondary: #666666,
  text-disabled: #999999,
  border: #e5e5e5,
  background: #f8f9fa,
  
  // 白色和黑色
  white: #ffffff,
  black: #000000
);

// ✅ 必须：确保足够的对比度
.text-on-primary {
  color: white; // 对比度 > 4.5:1
}

.text-on-background {
  color: #333333; // 对比度 > 7:1
}

// ❌ 禁止：使用过多颜色
/* 不要定义超过12种主要颜色 */

// ❌ 禁止：对比度不足
.low-contrast {
  /* color: #cccccc; 对比度不足 */
  /* background: #dddddd; */
}
```

#### 🌈 色彩语义规则
```scss
// ✅ 必须：使用语义化颜色
.status-colors {
  // 成功状态：绿色系
  &--success {
    color: #28a745;
    background: #d4edda;
  }
  
  // 警告状态：橙色系
  &--warning {
    color: #856404;
    background: #fff3cd;
  }
  
  // 错误状态：红色系
  &--error {
    color: #721c24;
    background: #f8d7da;
  }
  
  // 信息状态：蓝色系
  &--info {
    color: #0c5460;
    background: #d1ecf1;
  }
}

// ❌ 禁止：颜色语义混乱
.wrong-semantic {
  /* 错误：用绿色表示错误 */
  /* .error { color: green; } */
  
  /* 错误：用红色表示成功 */
  /* .success { color: red; } */
}
```

### 5.2 字体使用规则

#### 📝 字体系统规范
```scss
// ✅ 必须：使用系统字体栈
$font-family-base: -apple-system, BlinkMacSystemFont, 'Segoe UI', 
                   'Helvetica Neue', Arial, sans-serif, 
                   'Apple Color Emoji', 'Segoe UI Emoji';

// ✅ 必须：定义字体大小系统
$font-sizes: (
  xs: 10px,    // 极小文字
  sm: 12px,    // 小文字
  base: 14px,  // 基础文字
  lg: 16px,    // 大文字
  xl: 18px,    // 超大文字
  xxl: 20px,   // 标题文字
  xxxl: 24px   // 大标题
);

// ✅ 必须：定义字重系统
$font-weights: (
  light: 300,
  normal: 400,
  medium: 500,
  semibold: 600,
  bold: 700
);

// ✅ 必须：定义行高系统
$line-heights: (
  tight: 1.2,
  normal: 1.4,
  relaxed: 1.6,
  loose: 1.8
);

// 使用示例
.text-styles {
  // 标题样式
  &__title {
    font-size: map-get($font-sizes, xxl);
    font-weight: map-get($font-weights, semibold);
    line-height: map-get($line-heights, tight);
    color: #333333;
  }
  
  // 正文样式
  &__body {
    font-size: map-get($font-sizes, base);
    font-weight: map-get($font-weights, normal);
    line-height: map-get($line-heights, normal);
    color: #666666;
  }
  
  // 说明文字样式
  &__caption {
    font-size: map-get($font-sizes, sm);
    font-weight: map-get($font-weights, normal);
    line-height: map-get($line-heights, normal);
    color: #999999;
  }
}

// ❌ 禁止：使用过多字体大小
/* 不要定义超过8种字体大小 */

// ❌ 禁止：使用自定义字体
/* @import url('https://fonts.googleapis.com/css2?family=CustomFont'); */
/* font-family: 'CustomFont', sans-serif; */
```

### 5.3 图标使用规则

#### 🎯 图标系统规范
```typescript
// ✅ 必须：使用统一的图标库
export const iconRules = {
  // 图标来源
  source: 'vant-icons', // 使用Vant图标库
  
  // 图标尺寸
  sizes: {
    xs: '12px',
    sm: '16px',
    md: '20px',
    lg: '24px',
    xl: '32px'
  },
  
  // 图标颜色
  colors: {
    primary: '#007aff',
    secondary: '#666666',
    disabled: '#cccccc',
    success: '#28a745',
    warning: '#ffc107',
    error: '#dc3545'
  },
  
  // 使用规范
  usage: {
    // ✅ 必须：功能图标使用语义化命名
    functional: {
      home: 'home-o',
      search: 'search',
      filter: 'filter-o',
      settings: 'setting-o'
    },
    
    // ✅ 必须：状态图标使用统一风格
    status: {
      success: 'success',
      warning: 'warning-o',
      error: 'close',
      info: 'info-o'
    }
  }
}

// ❌ 禁止的图标使用
const forbiddenIconUsage = {
  // 禁止：混用不同风格的图标
  mixedStyles: false,
  
  // 禁止：使用过小的图标（< 16px）
  tooSmall: false,
  
  // 禁止：图标含义不明确
  ambiguousIcons: false,
  
  // 禁止：装饰性图标过多
  excessiveDecorative: false
}
```

## 6. 响应式设计规则

### 6.1 断点系统规则

#### 📱 断点定义规范
```scss
// ✅ 必须：使用标准断点系统
$breakpoints: (
  xs: 320px,   // 小屏手机
  sm: 375px,   // 中屏手机
  md: 414px,   // 大屏手机
  lg: 768px,   // 平板竖屏
  xl: 1024px,  // 平板横屏
  xxl: 1200px  // 桌面
);

// ✅ 必须：使用移动优先的媒体查询
@mixin respond-above($breakpoint) {
  @if map-has-key($breakpoints, $breakpoint) {
    @media (min-width: map-get($breakpoints, $breakpoint)) {
      @content;
    }
  }
}

// 使用示例
.responsive-grid {
  // 默认：单列布局（移动端）
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
  
  // 中屏手机：双列布局
  @include respond-above(sm) {
    grid-template-columns: repeat(2, 1fr);
  }
  
  // 平板：三列布局
  @include respond-above(lg) {
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
  }
  
  // 桌面：四列布局
  @include respond-above(xl) {
    grid-template-columns: repeat(4, 1fr);
    gap: 32px;
  }
}

// ❌ 禁止：桌面优先的媒体查询
/* @media (max-width: 768px) { } */

// ❌ 禁止：使用固定像素值
/* width: 375px; */
```

### 6.2 弹性布局规则

#### 🔧 Flexbox使用规范
```scss
// ✅ 必须：使用Flexbox进行布局
.flex-container {
  display: flex;
  
  // 水平居中
  &--center {
    justify-content: center;
    align-items: center;
  }
  
  // 两端对齐
  &--between {
    justify-content: space-between;
    align-items: center;
  }
  
  // 垂直布局
  &--column {
    flex-direction: column;
  }
  
  // 换行布局
  &--wrap {
    flex-wrap: wrap;
  }
}

.flex-item {
  // 等分布局
  &--equal {
    flex: 1;
  }
  
  // 固定宽度
  &--fixed {
    flex: 0 0 auto;
  }
  
  // 自适应宽度
  &--auto {
    flex: 0 1 auto;
  }
}

// ❌ 禁止：使用float布局
/* float: left; */
/* clear: both; */

// ❌ 禁止：使用table布局
/* display: table; */
/* display: table-cell; */
```

## 7. 可访问性规则

### 7.1 无障碍访问规范

#### ♿ 可访问性要求
```html
<!-- ✅ 必须：提供语义化的HTML结构 -->
<main role="main">
  <section aria-labelledby="dashboard-title">
    <h1 id="dashboard-title">销售仪表板</h1>
    
    <article aria-labelledby="sales-summary">
      <h2 id="sales-summary">销售汇总</h2>
      
      <!-- ✅ 必须：为数据提供描述性文本 -->
      <div class="metric-card" role="img" aria-label="本月销售额123万元，较上月增长15%">
        <span class="metric-title">本月销售额</span>
        <span class="metric-value">¥1,230,000</span>
        <span class="metric-trend" aria-label="增长15%">+15%</span>
      </div>
    </article>
  </section>
</main>

<!-- ❌ 禁止：使用无语义的div结构 -->
<div>
  <div>销售仪表板</div>
  <div>
    <div>销售汇总</div>
    <div>
      <div>本月销售额</div>
      <div>¥1,230,000</div>
      <div>+15%</div>
    </div>
  </div>
</div>
```

#### 🎯 焦点管理规则
```css
/* ✅ 必须：提供清晰的焦点指示器 */
.focusable-element:focus {
  outline: 2px solid #007aff;
  outline-offset: 2px;
  
  /* ❌ 禁止：移除焦点指示器 */
  /* outline: none; */
}

/* ✅ 必须：确保焦点顺序合理 */
.tab-navigation {
  .tab-item {
    &:focus {
      z-index: 1;
      position: relative;
    }
  }
}

/* ✅ 必须：跳过链接 */
.skip-link {
  position: absolute;
  top: -40px;
  left: 6px;
  background: #007aff;
  color: white;
  padding: 8px;
  text-decoration: none;
  border-radius: 4px;
  
  &:focus {
    top: 6px;
  }
}
```

### 7.2 屏幕阅读器支持

#### 🔊 ARIA标签规范
```html
<!-- ✅ 必须：为交互元素提供ARIA标签 -->
<button 
  aria-label="刷新销售数据"
  aria-describedby="refresh-help"
  @click="refreshData"
>
  <van-icon name="refresh" />
</button>
<div id="refresh-help" class="sr-only">
  点击刷新最新的销售数据
</div>

<!-- ✅ 必须：为表格提供标题和描述 -->
<table 
  role="table" 
  aria-labelledby="employee-table-title"
  aria-describedby="employee-table-desc"
>
  <caption id="employee-table-title">员工销售业绩表</caption>
  <div id="employee-table-desc" class="sr-only">
    显示所有员工的销售业绩数据，包括销售额、客户数等指标
  </div>
  
  <thead>
    <tr>
      <th scope="col">员工姓名</th>
      <th scope="col">销售额</th>
      <th scope="col">客户数</th>
    </tr>
  </thead>
  
  <tbody>
    <tr>
      <th scope="row">张三</th>
      <td>¥123,456</td>
      <td>25</td>
    </tr>
  </tbody>
</table>

<!-- ✅ 必须：为表单提供标签 -->
<form role="form" aria-labelledby="filter-form-title">
  <h3 id="filter-form-title">数据筛选</h3>
  
  <div class="form-group">
    <label for="date-range">日期范围</label>
    <input 
      id="date-range" 
      type="date" 
      aria-required="true"
      aria-describedby="date-range-help"
    />
    <div id="date-range-help" class="form-help">
      选择要查看的数据日期范围
    </div>
  </div>
</form>
```

## 8. 性能优化规则

### 8.1 资源优化规则

#### 🚀 图片优化规范
```typescript
// ✅ 必须：使用现代图片格式
export const imageOptimization = {
  // 格式选择
  formats: {
    photos: 'webp', // 照片使用WebP
    icons: 'svg',   // 图标使用SVG
    fallback: 'png' // 降级使用PNG
  },
  
  // 尺寸规范
  sizes: {
    thumbnail: '120x120',
    small: '240x240',
    medium: '480x480',
    large: '960x960'
  },
  
  // 质量设置
  quality: {
    webp: 80,
    jpeg: 85,
    png: 'auto'
  },
  
  // 懒加载
  lazyLoading: {
    enabled: true,
    threshold: '200px',
    placeholder: 'blur'
  }
}

// ❌ 禁止：使用未优化的图片
const forbiddenImageUsage = {
  // 禁止：使用过大的图片文件
  oversizedImages: false,
  
  // 禁止：不提供多种尺寸
  singleSize: false,
  
  // 禁止：不使用懒加载
  eagerLoading: false,
  
  // 禁止：使用GIF动画（性能差）
  gifAnimations: false
}
```

#### ⚡ 代码优化规范
```typescript
// ✅ 必须：使用代码分割
export const codeSplitting = {
  // 路由级别分割
  routeLevel: {
    enabled: true,
    chunkNames: 'descriptive' // 使用描述性chunk名称
  },
  
  // 组件级别分割
  componentLevel: {
    enabled: true,
    threshold: '50kb', // 超过50kb的组件进行分割
    
    // 懒加载组件
    lazyComponents: [
      'DataChart',
      'EmployeeTable',
      'TargetProgress'
    ]
  },
  
  // 第三方库分割
  vendorSplitting: {
    enabled: true,
    separateChunks: [
      'vue',
      'vant',
      'echarts'
    ]
  }
}

// ✅ 必须：使用Tree Shaking
export const treeShaking = {
  // 按需导入
  importOnDemand: {
    vant: true,
    lodash: true,
    echarts: true
  },
  
  // 移除未使用代码
  removeDeadCode: true,
  
  // 优化打包体积
  bundleAnalysis: true
}

// ❌ 禁止：全量导入大型库
/* import * as echarts from 'echarts' */
/* import { Button, Cell, ... } from 'vant' // 导入所有组件 */
```

### 8.2 运行时优化规则

#### 🔄 渲染优化规范
```vue
<!-- ✅ 必须：使用虚拟滚动处理大列表 -->
<template>
  <div class="virtual-list-container">
    <VirtualList
      :items="employeeList"
      :item-height="60"
      :container-height="400"
      v-slot="{ item, index }"
    >
      <EmployeeItem :employee="item" :key="item.id" />
    </VirtualList>
  </div>
</template>

<!-- ✅ 必须：使用v-memo优化重复渲染 -->
<template>
  <div class="sales-cards">
    <SalesCard
      v-for="card in salesCards"
      :key="card.id"
      v-memo="[card.value, card.trend]"
      :data="card"
    />
  </div>
</template>

<!-- ✅ 必须：使用Suspense处理异步组件 -->
<template>
  <Suspense>
    <template #default>
      <AsyncDataChart :data="chartData" />
    </template>
    <template #fallback>
      <div class="loading-skeleton">
        <SkeletonChart />
      </div>
    </template>
  </Suspense>
</template>

<!-- ❌ 禁止：在模板中使用复杂计算 -->
<template>
  <!-- 错误示例 -->
  <div>{{ expensiveCalculation(data) }}</div>
  
  <!-- 正确示例：使用计算属性 -->
  <div>{{ computedValue }}</div>
</template>
```

#### 💾 缓存策略规则
```typescript
// ✅ 必须：实现多层缓存策略
export const cachingStrategy = {
  // HTTP缓存
  httpCache: {
    staticAssets: '1y',      // 静态资源缓存1年
    apiResponses: '5m',      // API响应缓存5分钟
    images: '30d'            // 图片缓存30天
  },
  
  // 内存缓存
  memoryCache: {
    enabled: true,
    maxSize: '50MB',
    ttl: '30m',              // 30分钟过期
    
    // 缓存键策略
    keyStrategy: 'url+params'
  },
  
  // 本地存储缓存
  localStorage: {
    userPreferences: 'persistent',
    recentData: '24h',
    offlineData: '7d'
  },
  
  // Service Worker缓存
  serviceWorker: {
    enabled: true,
    strategy: 'cacheFirst',  // 缓存优先
    fallback: 'networkFirst' // 网络优先降级
  }
}

// ❌ 禁止：无缓存策略
const noCaching = {
  // 禁止：每次都重新请求相同数据
  alwaysFetch: false,
  
  // 禁止：不设置缓存头
  noCacheHeaders: false,
  
  // 禁止：不使用本地存储
  noLocalStorage: false
}
```

---

**文档结束**

> 📝 **说明**: 本文档定义了销售管理系统前端原型设计的完整规则体系，为设计和开发团队提供详细的规范指导。
> 
> 🔗 **相关文档**: 
> - [销售管理系统（SMS）前端原型设计步骤](./10、销售管理系统（SMS）前端原型设计步骤.md)
> - [销售管理系统 - 前端开发指南](./4、销售管理系统%20-%20前端开发指南%202.0.md)
> - [销售管理系统（SMS）项目规则](./9、销售管理系统（SMS）项目规则.md)

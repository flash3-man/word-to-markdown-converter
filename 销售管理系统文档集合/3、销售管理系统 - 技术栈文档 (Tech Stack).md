# 销售管理系统 - 技术栈文档 (Tech Stack)

**文档版本**: 1.0  
**更新日期**: 2025-08-20  
**文档状态**: 正式发布

## 文档修订历史

| 版本 | 日期 | 修订人 | 修订描述 |
|------|------|--------|----------|
| 1.0 | 2025-08-20 | 技术架构师 | 创建技术栈文档，定义前后端技术选型和架构设计 |

## 目录

1. [概述](#1-概述)
2. [前端技术栈](#2-前端技术栈)
3. [后端技术栈](#3-后端技术栈)
4. [数据库技术](#4-数据库技术)
5. [部署和运维](#5-部署和运维)
6. [第三方集成](#6-第三方集成)
7. [开发工具链](#7-开发工具链)

## 1. 概述

本文档详细说明销售管理系统（SMS）的技术栈选择和架构设计。系统采用现代化的全栈开发技术，确保高性能、可维护性和扩展性。所有技术选择均基于2025年业界最佳实践，符合项目需求和长期维护考虑。

### 1.1 技术选型原则

- **移动端优先**: H5技术实现跨平台兼容
- **微服务架构**: 模块化设计，便于扩展和维护
- **云原生**: 支持容器化部署和弹性扩缩容
- **高性能**: 优化用户体验和系统响应速度
- **安全性**: 数据安全和用户隐私保护

### 1.2 整体架构

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   移动端 H5     │    │   API Gateway   │    │   微服务集群    │
│                 │    │                 │    │                 │
│ - Vue.js 3.x    │◄──►│ - Nginx         │◄──►│ - Spring Boot   │
│ - TypeScript    │    │ - Load Balancer │    │ - Spring Cloud  │
│ - Vite          │    │ - Rate Limiting │    │ - Redis         │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                        │
                                                        ▼
                                               ┌─────────────────┐
                                               │   数据存储层    │
                                               │                 │
                                               │ - MySQL 8.0     │
                                               │ - Redis Cluster │
                                               │ - MinIO         │
                                               └─────────────────┘
```

## 2. 前端技术栈

### 2.1 核心框架

**Vue.js 3.x + TypeScript**

- **必须** 使用 Vue.js 3.x 作为主要前端框架
- **必须** 采用 Composition API 开发模式
- **必须** 使用 TypeScript 进行类型安全开发
- **充分利用** Vue 3 的响应式系统和性能优化

```typescript
// 组件示例 - 销售数据展示组件
<template>
  <div class="sales-dashboard">
    <div class="metrics-grid">
      <MetricCard
        v-for="metric in salesMetrics"
        :key="metric.id"
        :title="metric.title"
        :value="metric.value"
        :trend="metric.trend"
        @click="handleMetricClick(metric)"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useSalesStore } from '@/stores/sales'
import type { SalesMetric } from '@/types/sales'

interface Props {
  dateRange?: string
  department?: string
}

const props = withDefaults(defineProps<Props>(), {
  dateRange: 'current-month',
  department: 'all'
})

const salesStore = useSalesStore()
const loading = ref(false)

const salesMetrics = computed(() => salesStore.getMetricsByFilter({
  dateRange: props.dateRange,
  department: props.department
}))

const handleMetricClick = (metric: SalesMetric) => {
  // 跳转到详细页面
  router.push(`/sales/detail/${metric.id}`)
}

onMounted(async () => {
  loading.value = true
  await salesStore.fetchSalesData()
  loading.value = false
})
</script>
```

### 2.2 构建工具

**Vite 5.x**

- **必须** 使用 Vite 作为构建工具
- **必须** 配置开发环境热重载
- **必须** 优化生产环境打包体积

```typescript
// vite.config.ts
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { resolve } from 'path'

export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': resolve(__dirname, 'src'),
      '@components': resolve(__dirname, 'src/components'),
      '@stores': resolve(__dirname, 'src/stores'),
      '@types': resolve(__dirname, 'src/types')
    }
  },
  build: {
    target: 'es2015',
    outDir: 'dist',
    assetsDir: 'assets',
    rollupOptions: {
      output: {
        chunkFileNames: 'js/[name]-[hash].js',
        entryFileNames: 'js/[name]-[hash].js',
        assetFileNames: 'assets/[name]-[hash].[ext]'
      }
    }
  },
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8080',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, '')
      }
    }
  }
})
```

### 2.3 UI组件库

**Vant 4.x (移动端)**

- **必须** 使用 Vant 作为移动端UI组件库
- **必须** 按需引入组件，优化打包体积
- **必须** 自定义主题色彩和样式

```typescript
// main.ts
import { createApp } from 'vue'
import App from './App.vue'

// Vant 组件按需引入
import { 
  Button, 
  Cell, 
  CellGroup, 
  NavBar, 
  Tabbar, 
  TabbarItem,
  PullRefresh,
  List,
  Search,
  DatePicker
} from 'vant'

const app = createApp(App)

app.use(Button)
app.use(Cell)
app.use(CellGroup)
app.use(NavBar)
app.use(Tabbar)
app.use(TabbarItem)
app.use(PullRefresh)
app.use(List)
app.use(Search)
app.use(DatePicker)

app.mount('#app')
```

### 2.4 状态管理

**Pinia**

- **必须** 使用 Pinia 进行状态管理
- **必须** 模块化组织store
- **必须** 支持数据持久化

```typescript
// stores/sales.ts
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { SalesData, SalesMetric } from '@/types/sales'
import { salesApi } from '@/api/sales'

export const useSalesStore = defineStore('sales', () => {
  // 状态
  const salesData = ref<SalesData[]>([])
  const loading = ref(false)
  const currentDateRange = ref('current-month')

  // 计算属性
  const totalSales = computed(() => 
    salesData.value.reduce((sum, item) => sum + item.amount, 0)
  )

  const salesMetrics = computed((): SalesMetric[] => [
    {
      id: 'total-sales',
      title: '本月销售金额',
      value: totalSales.value,
      trend: 'up',
      indicatorId: 111
    },
    // 更多指标...
  ])

  // 方法
  const fetchSalesData = async (params?: any) => {
    loading.value = true
    try {
      const response = await salesApi.getSalesData(params)
      salesData.value = response.data
    } catch (error) {
      console.error('获取销售数据失败:', error)
    } finally {
      loading.value = false
    }
  }

  const getMetricsByFilter = (filter: any) => {
    // 根据筛选条件返回指标数据
    return salesMetrics.value.filter(metric => {
      // 筛选逻辑
      return true
    })
  }

  return {
    salesData,
    loading,
    currentDateRange,
    totalSales,
    salesMetrics,
    fetchSalesData,
    getMetricsByFilter
  }
})
```

### 2.5 路由管理

**Vue Router 4.x**

```typescript
// router/index.ts
import { createRouter, createWebHistory } from 'vue-router'
import type { RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    redirect: '/dashboard'
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: () => import('@/views/Dashboard.vue'),
    meta: { title: '首页', requiresAuth: true }
  },
  {
    path: '/employee-report',
    name: 'EmployeeReport',
    component: () => import('@/views/EmployeeReport.vue'),
    meta: { title: '员工月报', requiresAuth: true }
  },
  {
    path: '/target-management',
    name: 'TargetManagement',
    component: () => import('@/views/TargetManagement.vue'),
    meta: { title: '目标管理', requiresAuth: true }
  },
  {
    path: '/tv-screen',
    name: 'TvScreen',
    component: () => import('@/views/TvScreen.vue'),
    meta: { title: '电视大屏', requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫
router.beforeEach((to, from, next) => {
  if (to.meta.requiresAuth) {
    // 检查用户登录状态
    const token = localStorage.getItem('token')
    if (!token) {
      next('/login')
      return
    }
  }
  next()
})

export default router
```

## 3. 后端技术栈

### 3.1 核心框架

**Spring Boot 3.x + Spring Cloud**

- **必须** 使用 Spring Boot 3.x 作为微服务框架
- **必须** 采用 Spring Cloud 进行服务治理
- **必须** 使用 Java 17+ 版本

```java
// 主应用类
@SpringBootApplication
@EnableEurekaClient
@EnableFeignClients
public class SalesManagementApplication {
    public static void main(String[] args) {
        SpringApplication.run(SalesManagementApplication.class, args);
    }
}

// 销售数据服务
@RestController
@RequestMapping("/api/sales")
@Validated
public class SalesController {
    
    @Autowired
    private SalesService salesService;
    
    @GetMapping("/dashboard")
    public ResponseEntity<SalesDashboardVO> getDashboardData(
            @RequestParam @DateTimeFormat(pattern = "yyyy-MM-dd") LocalDate startDate,
            @RequestParam @DateTimeFormat(pattern = "yyyy-MM-dd") LocalDate endDate,
            @RequestParam(required = false) String department) {
        
        SalesDashboardVO dashboard = salesService.getDashboardData(startDate, endDate, department);
        return ResponseEntity.ok(dashboard);
    }
    
    @GetMapping("/employee-report")
    public ResponseEntity<PageResult<EmployeeReportVO>> getEmployeeReport(
            @Valid EmployeeReportQuery query) {
        
        PageResult<EmployeeReportVO> result = salesService.getEmployeeReport(query);
        return ResponseEntity.ok(result);
    }
}
```

### 3.2 数据访问层

**MyBatis-Plus**

```java
// 实体类
@Data
@TableName("sales_data")
public class SalesData {
    @TableId(type = IdType.AUTO)
    private Long id;
    
    @TableField("employee_id")
    private Long employeeId;
    
    @TableField("sales_amount")
    private BigDecimal salesAmount;
    
    @TableField("net_sales_amount")
    private BigDecimal netSalesAmount;
    
    @TableField("return_amount")
    private BigDecimal returnAmount;
    
    @TableField("customer_count")
    private Integer customerCount;
    
    @TableField("sales_date")
    private LocalDate salesDate;
    
    @TableField("create_time")
    private LocalDateTime createTime;
    
    @TableField("update_time")
    private LocalDateTime updateTime;
}

// Mapper接口
@Mapper
public interface SalesDataMapper extends BaseMapper<SalesData> {
    
    @Select("SELECT * FROM sales_data WHERE sales_date BETWEEN #{startDate} AND #{endDate}")
    List<SalesData> selectByDateRange(@Param("startDate") LocalDate startDate, 
                                     @Param("endDate") LocalDate endDate);
    
    @Select("SELECT employee_id, SUM(sales_amount) as total_sales " +
            "FROM sales_data WHERE sales_date = #{date} GROUP BY employee_id")
    List<EmployeeSalesVO> selectEmployeeSalesByDate(@Param("date") LocalDate date);
}
```

### 3.3 缓存技术

**Redis Cluster**

```java
// Redis配置
@Configuration
@EnableCaching
public class RedisConfig {
    
    @Bean
    public RedisTemplate<String, Object> redisTemplate(RedisConnectionFactory factory) {
        RedisTemplate<String, Object> template = new RedisTemplate<>();
        template.setConnectionFactory(factory);
        
        // 设置序列化器
        template.setKeySerializer(new StringRedisSerializer());
        template.setValueSerializer(new GenericJackson2JsonRedisSerializer());
        template.setHashKeySerializer(new StringRedisSerializer());
        template.setHashValueSerializer(new GenericJackson2JsonRedisSerializer());
        
        return template;
    }
    
    @Bean
    public CacheManager cacheManager(RedisConnectionFactory factory) {
        RedisCacheConfiguration config = RedisCacheConfiguration.defaultCacheConfig()
                .entryTtl(Duration.ofMinutes(30))
                .serializeKeysWith(RedisSerializationContext.SerializationPair
                        .fromSerializer(new StringRedisSerializer()))
                .serializeValuesWith(RedisSerializationContext.SerializationPair
                        .fromSerializer(new GenericJackson2JsonRedisSerializer()));
        
        return RedisCacheManager.builder(factory)
                .cacheDefaults(config)
                .build();
    }
}

// 缓存使用示例
@Service
public class SalesService {
    
    @Cacheable(value = "sales:dashboard", key = "#startDate + ':' + #endDate + ':' + #department")
    public SalesDashboardVO getDashboardData(LocalDate startDate, LocalDate endDate, String department) {
        // 业务逻辑
        return new SalesDashboardVO();
    }
    
    @CacheEvict(value = "sales:dashboard", allEntries = true)
    public void clearDashboardCache() {
        // 清除缓存
    }
}
```

### 3.4 任务调度

**XXL-Job**

```java
// 定时任务配置
@Component
public class SalesDataSyncJob {
    
    @Autowired
    private SalesDataSyncService syncService;
    
    @XxlJob("salesDataSyncJob")
    public void syncSalesData() {
        try {
            log.info("开始同步销售数据...");
            
            // 1. 从业务系统获取数据
            List<SalesRawData> rawData = syncService.fetchRawSalesData();
            
            // 2. 数据清洗和转换
            List<SalesData> cleanData = syncService.cleanAndTransformData(rawData);
            
            // 3. 保存到数据库
            syncService.saveSalesData(cleanData);
            
            // 4. 更新数据版本号
            syncService.updateDataVersion();
            
            log.info("销售数据同步完成，共处理 {} 条记录", cleanData.size());
            
        } catch (Exception e) {
            log.error("销售数据同步失败", e);
            throw new RuntimeException("数据同步失败", e);
        }
    }
}
```

## 4. 数据库技术

### 4.1 关系型数据库

**MySQL 8.0**

```sql
-- 销售数据表
CREATE TABLE sales_data (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    employee_id BIGINT NOT NULL COMMENT '员工ID',
    department_id BIGINT NOT NULL COMMENT '部门ID',
    sales_amount DECIMAL(15,2) NOT NULL DEFAULT 0 COMMENT '销售金额',
    net_sales_amount DECIMAL(15,2) NOT NULL DEFAULT 0 COMMENT '净销售额',
    return_amount DECIMAL(15,2) NOT NULL DEFAULT 0 COMMENT '退货金额',
    customer_count INT NOT NULL DEFAULT 0 COMMENT '客户数量',
    visit_count INT NOT NULL DEFAULT 0 COMMENT '拜访次数',
    sales_date DATE NOT NULL COMMENT '销售日期',
    data_version VARCHAR(32) NOT NULL COMMENT '数据版本号',
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_employee_date (employee_id, sales_date),
    INDEX idx_department_date (department_id, sales_date),
    INDEX idx_sales_date (sales_date),
    INDEX idx_data_version (data_version)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='销售数据表';

-- 目标管理表
CREATE TABLE target_management (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    target_name VARCHAR(100) NOT NULL COMMENT '目标名称',
    target_type ENUM('business', 'brand', 'product') NOT NULL COMMENT '目标类型',
    target_value DECIMAL(15,2) NOT NULL COMMENT '目标值',
    current_value DECIMAL(15,2) NOT NULL DEFAULT 0 COMMENT '当前完成值',
    department_id BIGINT COMMENT '部门ID',
    employee_id BIGINT COMMENT '员工ID',
    start_date DATE NOT NULL COMMENT '开始日期',
    end_date DATE NOT NULL COMMENT '结束日期',
    status ENUM('not_started', 'in_progress', 'completed', 'terminated') DEFAULT 'not_started',
    create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_type_status (target_type, status),
    INDEX idx_department (department_id),
    INDEX idx_employee (employee_id),
    INDEX idx_date_range (start_date, end_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='目标管理表';
```

### 4.2 缓存数据库

**Redis Cluster**

```yaml
# Redis集群配置
spring:
  redis:
    cluster:
      nodes:
        - 192.168.1.10:7000
        - 192.168.1.10:7001
        - 192.168.1.11:7000
        - 192.168.1.11:7001
        - 192.168.1.12:7000
        - 192.168.1.12:7001
      max-redirects: 3
    timeout: 3000ms
    lettuce:
      pool:
        max-active: 20
        max-idle: 10
        min-idle: 5
        max-wait: 3000ms
```

## 5. 部署和运维

### 5.1 容器化部署

**Docker + Kubernetes**

```dockerfile
# Dockerfile for Spring Boot
FROM openjdk:17-jre-slim

WORKDIR /app

COPY target/sales-management-*.jar app.jar

EXPOSE 8080

ENTRYPOINT ["java", "-jar", "app.jar"]
```

```yaml
# Kubernetes Deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: sales-management-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: sales-management-api
  template:
    metadata:
      labels:
        app: sales-management-api
    spec:
      containers:
      - name: api
        image: sales-management-api:latest
        ports:
        - containerPort: 8080
        env:
        - name: SPRING_PROFILES_ACTIVE
          value: "prod"
        resources:
          requests:
            memory: "512Mi"
            cpu: "500m"
          limits:
            memory: "1Gi"
            cpu: "1000m"
```

### 5.2 监控和日志

**Prometheus + Grafana + ELK**

```yaml
# application.yml - 监控配置
management:
  endpoints:
    web:
      exposure:
        include: health,info,metrics,prometheus
  endpoint:
    health:
      show-details: always
  metrics:
    export:
      prometheus:
        enabled: true
```

## 6. 第三方集成

### 6.1 文件存储

**MinIO**

```java
@Configuration
public class MinIOConfig {
    
    @Value("${minio.endpoint}")
    private String endpoint;
    
    @Value("${minio.accessKey}")
    private String accessKey;
    
    @Value("${minio.secretKey}")
    private String secretKey;
    
    @Bean
    public MinioClient minioClient() {
        return MinioClient.builder()
                .endpoint(endpoint)
                .credentials(accessKey, secretKey)
                .build();
    }
}
```

### 6.2 消息队列

**RabbitMQ**

```java
@Configuration
@EnableRabbit
public class RabbitConfig {
    
    @Bean
    public Queue salesDataQueue() {
        return QueueBuilder.durable("sales.data.sync").build();
    }
    
    @Bean
    public TopicExchange salesExchange() {
        return new TopicExchange("sales.exchange");
    }
    
    @Bean
    public Binding salesDataBinding() {
        return BindingBuilder.bind(salesDataQueue())
                .to(salesExchange())
                .with("sales.data.*");
    }
}
```

## 7. 开发工具链

### 7.1 代码质量

- **ESLint + Prettier**: 前端代码规范
- **SonarQube**: 代码质量检查
- **Checkstyle**: Java代码规范

### 7.2 CI/CD

- **GitLab CI**: 持续集成
- **Docker Registry**: 镜像仓库
- **Kubernetes**: 容器编排

### 7.3 API文档

- **Swagger/OpenAPI**: API文档生成
- **Postman**: API测试

### 7.4 版本控制

**Git + GitLab**

```yaml
# .gitlab-ci.yml
stages:
  - test
  - build
  - deploy

variables:
  MAVEN_OPTS: "-Dmaven.repo.local=$CI_PROJECT_DIR/.m2/repository"

cache:
  paths:
    - .m2/repository/
    - node_modules/

test:
  stage: test
  script:
    - mvn test
    - npm run test:unit

build:
  stage: build
  script:
    - mvn clean package
    - docker build -t $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA .
    - docker push $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA

deploy:
  stage: deploy
  script:
    - kubectl set image deployment/sales-api api=$CI_REGISTRY_IMAGE:$CI_COMMIT_SHA
  only:
    - main
```

---

**文档结束**

> 📝 **说明**: 本文档定义了销售管理系统的完整技术栈，为开发团队提供技术选型和架构指导。
>
> 🔗 **相关文档**:
> - [销售管理系统 - 前端开发指南](./4、销售管理系统%20-%20前端开发指南%202.0.md)
> - [销售管理系统 - 后端结构文档](./5、销售管理系统%20-%20后端结构文档.md)
> - [销售管理系统 - 数据库设计文档](./6、销售管理系统%20-%20数据库设计文档.md)

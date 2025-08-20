# 销售管理系统（SMS）项目规则

**文档版本**: 1.0  
**更新日期**: 2025-08-20  
**文档状态**: 正式发布

## 文档修订历史

| 版本 | 日期 | 修订人 | 修订描述 |
|------|------|--------|----------|
| 1.0 | 2025-08-20 | 项目经理 | 创建项目规则文档，定义开发规范和业务规则 |

## 目录

1. [项目管理规则](#1-项目管理规则)
2. [开发规范](#2-开发规范)
3. [业务规则](#3-业务规则)
4. [数据规则](#4-数据规则)
5. [安全规则](#5-安全规则)
6. [质量规则](#6-质量规则)
7. [部署规则](#7-部署规则)
8. [运维规则](#8-运维规则)

## 1. 项目管理规则

### 1.1 团队协作规则

#### 沟通规则
- **每日站会**: 每天上午9:30，时长不超过15分钟
- **周例会**: 每周五下午3:00，回顾本周进展和下周计划
- **里程碑评审**: 每个里程碑完成后48小时内召开评审会
- **紧急沟通**: 使用钉钉群组，重要事项需@相关人员

#### 任务管理规则
- **任务分配**: 通过Jira系统分配，明确负责人和截止时间
- **进度更新**: 每日更新任务状态，包括完成度和遇到的问题
- **任务变更**: 需经过项目经理审批，评估影响范围
- **延期处理**: 提前24小时报告可能延期的任务

#### 文档管理规则
- **文档存储**: 统一使用Confluence进行文档管理
- **版本控制**: 重要文档需要版本号，格式为v1.0.0
- **文档评审**: 技术文档需要至少2人评审通过
- **更新通知**: 文档更新后需通知相关团队成员

### 1.2 变更管理规则

#### 需求变更流程
1. **变更申请**: 填写变更申请表，说明变更原因和影响
2. **影响评估**: 技术团队评估技术影响，项目经理评估进度影响
3. **变更审批**: 项目委员会审批重大变更，项目经理审批小变更
4. **变更实施**: 按照批准的变更计划执行
5. **变更验证**: 验证变更效果，更新相关文档

#### 变更分类标准
- **重大变更**: 影响核心功能、架构设计或项目进度超过1周
- **一般变更**: 影响非核心功能或项目进度1-3天
- **小变更**: 界面调整、文案修改等，影响进度不超过1天

### 1.3 风险管理规则

#### 风险识别规则
- **每周风险评估**: 团队成员主动识别和报告风险
- **风险登记**: 所有识别的风险需登记在风险登记册中
- **风险分级**: 按照概率和影响程度分为高、中、低三级
- **应对策略**: 每个风险都需要制定应对策略

#### 风险应对原则
- **高风险**: 必须制定详细的应对计划和备选方案
- **中风险**: 制定监控措施和应对策略
- **低风险**: 定期监控，必要时采取行动

## 2. 开发规范

### 2.1 代码规范

#### 命名规范
```typescript
// 变量命名 - camelCase
const userName = 'john'
const isLoading = false
const userList = []

// 常量命名 - UPPER_SNAKE_CASE
const API_BASE_URL = 'https://api.example.com'
const MAX_RETRY_COUNT = 3

// 函数命名 - camelCase，动词开头
function getUserInfo() {}
function validateForm() {}
function handleClick() {}

// 类命名 - PascalCase
class UserService {}
class SalesController {}

// 接口命名 - PascalCase，I开头
interface IUserRepository {}
interface ISalesService {}

// 枚举命名 - PascalCase
enum UserStatus {
  ACTIVE = 'active',
  INACTIVE = 'inactive'
}
```

#### 注释规范
```java
/**
 * 销售数据服务类
 * 
 * @author 张三
 * @version 1.0.0
 * @since 2025-08-20
 */
@Service
public class SalesService {
    
    /**
     * 获取销售仪表板数据
     * 
     * @param startDate 开始日期
     * @param endDate 结束日期
     * @param department 部门筛选条件，可选
     * @return 销售仪表板数据
     * @throws BusinessException 业务异常
     */
    public SalesDashboard getDashboard(LocalDate startDate, LocalDate endDate, String department) {
        // 实现逻辑
    }
}
```

#### 代码结构规范
```typescript
// Vue组件结构顺序
<template>
  <!-- 模板内容 -->
</template>

<script setup lang="ts">
// 1. 导入语句
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'

// 2. 类型定义
interface Props {
  title: string
  data: any[]
}

// 3. Props和Emits
const props = defineProps<Props>()
const emit = defineEmits<{
  change: [value: string]
}>()

// 4. 响应式数据
const loading = ref(false)
const formData = ref({})

// 5. 计算属性
const filteredData = computed(() => {
  // 计算逻辑
})

// 6. 方法
const handleSubmit = () => {
  // 处理逻辑
}

// 7. 生命周期
onMounted(() => {
  // 初始化逻辑
})
</script>

<style lang="scss" scoped>
/* 样式内容 */
</style>
```

### 2.2 Git规范

#### 分支管理规范
```bash
# 分支命名规范
main                    # 主分支，生产环境代码
develop                 # 开发分支，集成最新功能
feature/user-login      # 功能分支
bugfix/fix-login-error  # 缺陷修复分支
hotfix/urgent-fix       # 紧急修复分支
release/v1.0.0          # 发布分支
```

#### 提交信息规范
```bash
# 提交信息格式
<type>(<scope>): <subject>

<body>

<footer>

# 示例
feat(user): 添加用户登录功能

- 实现用户名密码登录
- 添加JWT token验证
- 集成验证码功能

Closes #123
```

#### 提交类型说明
- **feat**: 新功能
- **fix**: 缺陷修复
- **docs**: 文档更新
- **style**: 代码格式调整
- **refactor**: 代码重构
- **test**: 测试相关
- **chore**: 构建过程或辅助工具的变动

### 2.3 代码评审规范

#### 评审流程
1. **创建Pull Request**: 开发完成后创建PR，填写详细描述
2. **自动检查**: CI/CD流水线自动运行测试和代码检查
3. **人工评审**: 至少需要2名评审者通过
4. **修改完善**: 根据评审意见修改代码
5. **合并代码**: 评审通过后合并到目标分支

#### 评审检查点
- **功能正确性**: 代码是否实现了预期功能
- **代码质量**: 是否遵循编码规范和最佳实践
- **性能考虑**: 是否存在性能问题
- **安全性**: 是否存在安全漏洞
- **测试覆盖**: 是否有足够的测试用例

## 3. 业务规则

### 3.1 数据验证规则

#### 销售数据验证
```java
// 销售金额验证规则
public class SalesDataValidator {
    
    /**
     * 销售金额必须大于等于0
     */
    public static boolean validateSalesAmount(BigDecimal amount) {
        return amount != null && amount.compareTo(BigDecimal.ZERO) >= 0;
    }
    
    /**
     * 净销售额不能大于销售金额
     */
    public static boolean validateNetSalesAmount(BigDecimal salesAmount, BigDecimal netSalesAmount) {
        if (salesAmount == null || netSalesAmount == null) {
            return false;
        }
        return netSalesAmount.compareTo(salesAmount) <= 0;
    }
    
    /**
     * 销售日期不能是未来日期
     */
    public static boolean validateSalesDate(LocalDate salesDate) {
        return salesDate != null && !salesDate.isAfter(LocalDate.now());
    }
}
```

#### 用户输入验证
```typescript
// 前端表单验证规则
export const validationRules = {
  // 用户名验证
  username: [
    { required: true, message: '请输入用户名' },
    { min: 3, max: 20, message: '用户名长度为3-20个字符' },
    { pattern: /^[a-zA-Z0-9_]+$/, message: '用户名只能包含字母、数字和下划线' }
  ],
  
  // 密码验证
  password: [
    { required: true, message: '请输入密码' },
    { min: 8, max: 20, message: '密码长度为8-20个字符' },
    { pattern: /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)/, message: '密码必须包含大小写字母和数字' }
  ],
  
  // 邮箱验证
  email: [
    { required: true, message: '请输入邮箱' },
    { type: 'email', message: '请输入正确的邮箱格式' }
  ],
  
  // 手机号验证
  phone: [
    { required: true, message: '请输入手机号' },
    { pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号格式' }
  ]
}
```

### 3.2 业务流程规则

#### 数据同步规则
1. **同步时间**: 每天凌晨2:00执行数据同步
2. **数据版本**: 每次同步生成新的数据版本号
3. **失败处理**: 同步失败时保持上一版本数据，发送告警
4. **数据校验**: 同步完成后进行数据完整性校验
5. **回滚机制**: 发现数据异常时可回滚到上一版本

#### 目标管理规则
1. **目标设定**: 只有管理员可以设定和修改目标
2. **目标周期**: 目标周期不能重叠，结束时间必须晚于开始时间
3. **进度计算**: 目标进度每小时自动计算一次
4. **完成判定**: 当前值达到或超过目标值时标记为完成
5. **目标调整**: 目标调整需要记录调整原因和调整人

#### 权限控制规则
1. **角色分离**: 普通用户只能查看数据，管理员可以管理配置
2. **数据隔离**: 用户只能查看所属部门的数据
3. **操作日志**: 所有重要操作都需要记录日志
4. **会话管理**: 用户会话超时时间为2小时
5. **密码策略**: 密码90天强制更换，不能重复使用最近5次密码

### 3.3 异常处理规则

#### 系统异常处理
```java
// 全局异常处理器
@RestControllerAdvice
public class GlobalExceptionHandler {
    
    /**
     * 业务异常处理
     */
    @ExceptionHandler(BusinessException.class)
    public ResponseEntity<ApiResponse<Void>> handleBusinessException(BusinessException e) {
        log.warn("业务异常: {}", e.getMessage());
        return ResponseEntity.status(HttpStatus.UNPROCESSABLE_ENTITY)
                .body(ApiResponse.error(422, e.getMessage()));
    }
    
    /**
     * 参数验证异常处理
     */
    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<ApiResponse<Void>> handleValidationException(MethodArgumentNotValidException e) {
        String message = e.getBindingResult().getFieldErrors().stream()
                .map(FieldError::getDefaultMessage)
                .collect(Collectors.joining(", "));
        
        return ResponseEntity.badRequest()
                .body(ApiResponse.error(400, message));
    }
    
    /**
     * 系统异常处理
     */
    @ExceptionHandler(Exception.class)
    public ResponseEntity<ApiResponse<Void>> handleException(Exception e) {
        log.error("系统异常", e);
        return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                .body(ApiResponse.error(500, "系统内部错误"));
    }
}
```

## 4. 数据规则

### 4.1 数据完整性规则

#### 主键规则
- 所有表必须有主键
- 主键使用BIGINT类型的自增ID
- 业务主键使用唯一索引约束

#### 外键规则
- 重要的关联关系使用外键约束
- 外键字段命名格式：关联表名_id
- 删除时使用逻辑删除，不使用物理删除

#### 非空规则
- 核心业务字段不允许为NULL
- 可选字段允许为NULL，但需要有默认值处理逻辑
- 字符串字段不允许空字符串，使用NULL表示无值

### 4.2 数据格式规则

#### 日期时间格式
```sql
-- 日期字段使用DATE类型
sales_date DATE NOT NULL

-- 时间戳字段使用TIMESTAMP类型
create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP

-- 前端日期格式统一使用ISO 8601
"2025-08-20T10:30:00Z"
```

#### 金额字段格式
```sql
-- 金额字段使用DECIMAL(15,2)
sales_amount DECIMAL(15,2) NOT NULL DEFAULT 0

-- 前端金额显示格式
¥123,456.78
```

#### 状态字段格式
```sql
-- 状态字段使用ENUM类型
status ENUM('active', 'inactive', 'deleted') DEFAULT 'active'

-- 避免使用数字状态码，使用有意义的字符串
```

### 4.3 数据安全规则

#### 敏感数据处理
- 密码必须使用BCrypt加密存储
- 个人信息需要脱敏处理
- 重要数据传输使用HTTPS加密
- 数据库连接使用SSL加密

#### 数据备份规则
- 每日凌晨3:00进行全量备份
- 每4小时进行增量备份
- 备份数据保留30天
- 备份文件需要加密存储

## 5. 安全规则

### 5.1 认证授权规则

#### JWT Token规则
```java
// Token配置
public class JwtConfig {
    public static final String SECRET_KEY = "your-secret-key";
    public static final long EXPIRATION_TIME = 7200000; // 2小时
    public static final String TOKEN_PREFIX = "Bearer ";
    public static final String HEADER_STRING = "Authorization";
}

// Token验证规则
- Token过期时间：2小时
- Token刷新：过期前30分钟可刷新
- Token撤销：用户登出时加入黑名单
- Token签名：使用HS256算法
```

#### 权限控制规则
```java
// 权限注解使用
@PreAuthorize("hasRole('ADMIN')")
public void adminOnlyMethod() {}

@PreAuthorize("hasRole('USER') and #userId == authentication.principal.id")
public void userDataAccess(Long userId) {}

// 权限级别定义
- SUPER_ADMIN: 超级管理员，所有权限
- ADMIN: 管理员，管理权限
- MANAGER: 经理，部门数据权限
- USER: 普通用户，个人数据权限
```

### 5.2 数据安全规则

#### SQL注入防护
```java
// 使用参数化查询
@Query("SELECT u FROM User u WHERE u.username = :username")
User findByUsername(@Param("username") String username);

// 禁止字符串拼接SQL
// 错误示例：
// String sql = "SELECT * FROM users WHERE name = '" + name + "'";

// 正确示例：
// String sql = "SELECT * FROM users WHERE name = ?";
```

#### XSS防护
```typescript
// 前端输入过滤
import DOMPurify from 'dompurify'

function sanitizeInput(input: string): string {
  return DOMPurify.sanitize(input)
}

// 后端输出编码
@JsonSerialize(using = HtmlEscapeSerializer.class)
private String content;
```

### 5.3 接口安全规则

#### 请求限流规则
```java
// 接口限流注解
@RateLimiter(key = "user_login", rate = 5, interval = 60) // 每分钟5次
public ResponseEntity<LoginResponse> login(@RequestBody LoginRequest request) {}

@RateLimiter(key = "api_call", rate = 100, interval = 60) // 每分钟100次
public ResponseEntity<ApiResponse> getData() {}
```

#### 参数验证规则
```java
// 输入参数验证
public class LoginRequest {
    @NotBlank(message = "用户名不能为空")
    @Size(min = 3, max = 20, message = "用户名长度为3-20个字符")
    private String username;
    
    @NotBlank(message = "密码不能为空")
    @Size(min = 8, max = 20, message = "密码长度为8-20个字符")
    private String password;
}
```

## 6. 质量规则

### 6.1 代码质量规则

#### 代码覆盖率要求
- 单元测试覆盖率 ≥ 80%
- 集成测试覆盖率 ≥ 60%
- 核心业务逻辑覆盖率 ≥ 90%
- 新增代码覆盖率 ≥ 85%

#### 代码复杂度要求
- 圈复杂度 ≤ 10
- 方法行数 ≤ 50行
- 类行数 ≤ 500行
- 参数个数 ≤ 5个

#### 代码重复率要求
- 代码重复率 ≤ 5%
- 重复代码块 ≥ 6行需要重构
- 相似代码需要提取公共方法

### 6.2 性能质量规则

#### 响应时间要求
- 页面加载时间 ≤ 3秒
- API接口响应时间 ≤ 2秒
- 数据库查询时间 ≤ 1秒
- 文件上传时间 ≤ 10秒

#### 并发性能要求
- 支持1000并发用户
- 系统吞吐量 ≥ 500 TPS
- 错误率 ≤ 0.1%
- 系统可用性 ≥ 99.5%

### 6.3 测试质量规则

#### 测试分层策略
```
单元测试 (70%)
├── Service层测试
├── Repository层测试
└── Util工具类测试

集成测试 (20%)
├── Controller层测试
├── API接口测试
└── 数据库集成测试

端到端测试 (10%)
├── 用户场景测试
├── 业务流程测试
└── 兼容性测试
```

#### 测试用例要求
- 每个公共方法都需要测试用例
- 测试用例需要覆盖正常流程和异常流程
- 边界值测试必须包含
- 测试数据需要独立，不依赖外部环境

## 7. 部署规则

### 7.1 环境管理规则

#### 环境分类
```yaml
# 开发环境 (dev)
- 用途: 开发人员日常开发测试
- 数据: 模拟数据
- 更新频率: 实时更新

# 测试环境 (test)  
- 用途: 功能测试、集成测试
- 数据: 脱敏的生产数据
- 更新频率: 每日更新

# 预生产环境 (staging)
- 用途: 用户验收测试、性能测试
- 数据: 生产数据副本
- 更新频率: 版本发布前更新

# 生产环境 (prod)
- 用途: 正式对外提供服务
- 数据: 真实业务数据
- 更新频率: 版本发布时更新
```

#### 配置管理规则
```yaml
# 配置文件命名规范
application.yml              # 公共配置
application-dev.yml          # 开发环境配置
application-test.yml         # 测试环境配置
application-staging.yml      # 预生产环境配置
application-prod.yml         # 生产环境配置

# 敏感信息处理
- 数据库密码使用环境变量
- API密钥使用配置中心
- 证书文件使用密钥管理服务
```

### 7.2 发布流程规则

#### 发布步骤
1. **代码合并**: 功能分支合并到release分支
2. **自动构建**: CI/CD流水线自动构建和测试
3. **部署测试**: 部署到测试环境进行验证
4. **用户验收**: 业务方进行验收测试
5. **生产部署**: 部署到生产环境
6. **发布验证**: 验证生产环境功能正常
7. **发布通知**: 通知相关人员发布完成

#### 回滚策略
- 发布后30分钟内发现问题立即回滚
- 回滚操作需要项目经理授权
- 回滚后需要分析问题原因
- 重新发布前必须修复问题

## 8. 运维规则

### 8.1 监控规则

#### 系统监控指标
```yaml
# 应用监控
- CPU使用率 < 80%
- 内存使用率 < 85%
- 磁盘使用率 < 90%
- 网络延迟 < 100ms

# 业务监控
- 接口响应时间 < 2s
- 接口成功率 > 99%
- 用户登录成功率 > 95%
- 数据同步成功率 > 99%
```

#### 告警规则
```yaml
# 告警级别
Critical: 系统不可用，需要立即处理
Warning: 系统异常，需要关注处理
Info: 系统信息，仅记录日志

# 告警通知
- Critical: 电话 + 短信 + 邮件
- Warning: 短信 + 邮件
- Info: 邮件

# 告警处理时间
- Critical: 15分钟内响应
- Warning: 1小时内响应
- Info: 24小时内处理
```

### 8.2 日志管理规则

#### 日志级别规范
```java
// 日志级别使用规范
log.error("系统错误，需要立即处理", exception);
log.warn("系统警告，需要关注");
log.info("重要业务信息");
log.debug("调试信息，仅开发环境");
log.trace("详细跟踪信息");
```

#### 日志格式规范
```json
{
  "timestamp": "2025-08-20T10:30:00.000Z",
  "level": "INFO",
  "logger": "com.company.sales.service.SalesService",
  "message": "用户登录成功",
  "userId": "12345",
  "traceId": "abc123def456",
  "thread": "http-nio-8080-exec-1"
}
```

### 8.3 备份恢复规则

#### 备份策略
- **数据库备份**: 每日全量备份 + 每4小时增量备份
- **文件备份**: 每日备份应用文件和配置文件
- **代码备份**: Git仓库多地备份
- **备份验证**: 每周验证备份文件完整性

#### 恢复流程
1. **故障确认**: 确认故障类型和影响范围
2. **恢复决策**: 选择合适的恢复策略
3. **数据恢复**: 从备份恢复数据
4. **服务恢复**: 重启应用服务
5. **功能验证**: 验证系统功能正常
6. **故障总结**: 分析故障原因，制定预防措施

---

**文档结束**

> 📝 **说明**: 本文档定义了销售管理系统项目的完整规则体系，为项目团队提供规范化的工作指导。
> 
> 🔗 **相关文档**: 
> - [销售管理系统 - 实现计划](./7、销售管理系统%20-%20实现计划.md)
> - [销售管理系统 - 详细开发步骤](./8、销售管理系统%20-%20详细开发步骤.md)
> - [销售管理系统 - 前端开发指南](./4、销售管理系统%20-%20前端开发指南%202.0.md)

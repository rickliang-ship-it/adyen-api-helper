# Adyen API Helper

[English](#english) | [中文](#中文)

---

<a name="english"></a>

## English

A simple REST API wrapper for making Adyen Payments API requests easily.

### Setup

#### 1. Get Adyen API Credentials

You need to obtain your Adyen API credentials:

1. **Sign up for Adyen Test Account:**
   - Go to https://www.adyen.com/signup
   - Create a test account (free for testing)

2. **Get Your API Key:**
   - Log in to your Adyen Customer Area (https://ca-test.adyen.com)
   - Navigate to: Developers → API credentials
   - Create a new API credential or use an existing one
   - Generate and copy the API key

3. **Get Your Merchant Account:**
   - In the Customer Area, go to Account → Merchant accounts
   - Copy your merchant account name (e.g., "YourCompanyECOM")

#### 2. Install Dependencies

```bash
cd adyen-api-helper
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

#### 3. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:
```
ADYEN_API_KEY=your_actual_api_key_here
ADYEN_MERCHANT_ACCOUNT=YourMerchantAccountECOM
ADYEN_ENVIRONMENT=test
```

#### 4. Run the Server

```bash
python3 main.py
```

The API will be available at `http://localhost:8000`

### API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Available Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API overview |
| `/health` | GET | Health check |
| `/payment-methods` | POST | Get available payment methods |
| `/sessions` | POST | Create payment session (Drop-in integration) |
| `/payments` | POST | Create payment request |
| `/payment-details` | POST | Submit additional payment details |

### Example Requests

#### Get Available Payment Methods

```bash
curl -X POST http://localhost:8000/payment-methods \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD",
    "country_code": "US"
  }'
```

#### Create a Payment Session

```bash
curl -X POST http://localhost:8000/sessions \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD",
    "reference": "TEST-ORDER-123",
    "return_url": "https://your-website.com/checkout/complete",
    "country_code": "US"
  }'
```

#### Create a Payment (Card)

```bash
curl -X POST http://localhost:8000/payments \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD",
    "reference": "TEST-PAYMENT-001",
    "return_url": "https://your-website.com/return",
    "payment_method": {
      "type": "scheme",
      "number": "4111111111111111",
      "expiryMonth": "03",
      "expiryYear": "2030",
      "holderName": "Test User",
      "cvc": "737"
    }
  }'
```

#### Submit Additional Payment Details

For 3D Secure or other additional verification scenarios:

```bash
curl -X POST http://localhost:8000/payment-details \
  -H "Content-Type: application/json" \
  -d '{
    "details": {
      "MD": "md_value_from_issuer",
      "PaRes": "pares_value_from_issuer"
    }
  }'
```

### Quick Test

Run the included example script:

```bash
./examples.sh
```

This will execute sample requests for all endpoints to quickly verify your setup.

### Important Notes

#### Amount Format
- Amounts are in minor units (e.g., 1000 = $10.00 for USD)
- EUR: 1000 = €10.00
- JPY: 1000 = ¥1000 (no decimal places for Japanese Yen)

#### Test Card Numbers
Use official Adyen test card numbers: https://docs.adyen.com/development-resources/testing/test-card-numbers

Common test cards:
- Visa (success): `4111111111111111`
- Mastercard (success): `5555444433331111`
- 3D Secure 2 test: `4917610000000000`

#### Environment Switching
- **Test environment**: `ADYEN_ENVIRONMENT=test` (default)
- **Production environment**: `ADYEN_ENVIRONMENT=live` (requires production credentials)

### Project Structure

```
adyen-api-helper/
├── main.py              # FastAPI application main file
├── adyen_client.py      # Adyen API client wrapper
├── config.py            # Configuration management
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
├── .gitignore          # Git ignore file
├── examples.sh         # Example request script
└── README.md           # Documentation
```

### Security

⚠️ **Important Security Tips:**

1. **Never commit your `.env` file** to the repository
2. **Keep your API Key secure**, don't expose it in logs or frontend code
3. **Use environment-specific credentials** (separate test/production)
4. **For production deployment**, implement proper authentication on this API wrapper layer
5. **Use HTTPS** in production environments

### TypeScript/Node.js Alternative

If you prefer TypeScript, Adyen provides an official Node.js SDK:

```bash
npm install @adyen/api-library
```

Official documentation: https://docs.adyen.com/development-resources/libraries#javascript

### Extended Features

Current implementation includes basic Payments API. You can easily extend to support:

- ✅ Payments API (implemented)
- ⬜ Refunds API
- ⬜ Payouts API
- ⬜ Recurring Payments
- ⬜ Management API
- ⬜ Webhooks handling

Want to add more features? Feel free to add new methods in `adyen_client.py`!

### Troubleshooting

#### Common Errors

**401 Unauthorized**
- Check if API Key is correct
- Confirm API Key is activated with proper permissions

**403 Forbidden**
- Check if Merchant Account name is correct
- Verify IP address is in the allowlist (if configured)

**422 Validation Error**
- Check request parameter format
- Verify amount, currency code, and other fields meet specifications

### Get Help

- Documentation: https://docs.adyen.com
- API Explorer: https://docs.adyen.com/api-explorer/

---

<a name="中文"></a>

## 中文

一个简单的 REST API 封装工具，用于轻松调用 Adyen Payments API。

### 快速开始

#### 1. 获取 Adyen API 凭证

**Adyen 内部员工注意：**
- 登录 Adyen Customer Area (https://ca-test.adyen.com)
- 导航至：Developers → API credentials
- 创建新的 API 凭证或使用现有凭证
- 生成并复制 API key
- 在 Account → Merchant accounts 中找到你的 merchant account 名称

**外部开发者：**
- 访问 https://www.adyen.com/signup 注册测试账户（免费）
- 按照上述步骤获取凭证

#### 2. 安装依赖

```bash
cd adyen-api-helper
python3 -m venv .venv
source .venv/bin/activate  # Windows 系统: .venv\Scripts\activate
pip install -r requirements.txt
```

#### 3. 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的凭证：
```
ADYEN_API_KEY=你的实际API密钥
ADYEN_MERCHANT_ACCOUNT=你的商户账户名称
ADYEN_ENVIRONMENT=test
```

#### 4. 启动服务器

```bash
python3 main.py
```

API 服务将运行在 `http://localhost:8000`

### API 文档

启动服务后，访问以下地址查看完整文档：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 可用端点

| 端点 | 方法 | 说明 |
|------|------|------|
| `/` | GET | API 概览 |
| `/health` | GET | 健康检查 |
| `/payment-methods` | POST | 获取可用支付方式 |
| `/sessions` | POST | 创建支付会话 (Drop-in 集成) |
| `/payments` | POST | 创建支付请求 |
| `/payment-details` | POST | 提交额外支付详情 |

### 示例请求

#### 获取可用支付方式

```bash
curl -X POST http://localhost:8000/payment-methods \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD",
    "country_code": "US"
  }'
```

**响应示例：**
```json
{
  "paymentMethods": [
    {
      "name": "Credit Card",
      "type": "scheme"
    },
    {
      "name": "PayPal",
      "type": "paypal"
    }
  ]
}
```

#### 创建支付会话

用于 Adyen Drop-in 或 Components 集成：

```bash
curl -X POST http://localhost:8000/sessions \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD",
    "reference": "TEST-ORDER-123",
    "return_url": "https://your-website.com/checkout/complete",
    "country_code": "US"
  }'
```

**响应包含：**
- `sessionData`: 用于前端初始化
- `id`: Session ID
- `sessionData`: Base64 编码的会话数据

#### 创建卡支付

```bash
curl -X POST http://localhost:8000/payments \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD",
    "reference": "TEST-PAYMENT-001",
    "return_url": "https://your-website.com/return",
    "payment_method": {
      "type": "scheme",
      "number": "4111111111111111",
      "expiryMonth": "03",
      "expiryYear": "2030",
      "holderName": "Test User",
      "cvc": "737"
    }
  }'
```

#### 提交额外支付详情

用于 3D Secure 或其他需要额外验证的场景：

```bash
curl -X POST http://localhost:8000/payment-details \
  -H "Content-Type: application/json" \
  -d '{
    "details": {
      "MD": "md_value_from_issuer",
      "PaRes": "pares_value_from_issuer"
    }
  }'
```

### 快速测试

运行包含的示例脚本：

```bash
./examples.sh
```

这将执行所有端点的示例请求，帮助你快速验证设置。

### 重要说明

#### 金额格式
- 金额使用最小货币单位（如：USD 的 1000 = $10.00）
- EUR: 1000 = €10.00
- JPY: 1000 = ¥1000（日元无小数位）

#### 测试卡号
使用 Adyen 官方测试卡号：https://docs.adyen.com/development-resources/testing/test-card-numbers

常用测试卡：
- Visa (成功): `4111111111111111`
- Mastercard (成功): `5555444433331111`
- 3D Secure 2 测试: `4917610000000000`

#### 环境切换
- **测试环境**: `ADYEN_ENVIRONMENT=test`（默认）
- **生产环境**: `ADYEN_ENVIRONMENT=live`（需要生产凭证）

### 项目结构

```
adyen-api-helper/
├── main.py              # FastAPI 应用主文件
├── adyen_client.py      # Adyen API 客户端封装
├── config.py            # 配置管理
├── requirements.txt     # Python 依赖
├── .env.example         # 环境变量模板
├── .gitignore          # Git 忽略文件
├── examples.sh         # 示例请求脚本
└── README.md           # 文档（中英双语）
```

### 安全建议

⚠️ **重要安全提示：**

1. **永远不要提交 `.env` 文件**到代码仓库
2. **保护好你的 API Key**，不要在日志或前端代码中暴露
3. **使用环境专用凭证**（测试/生产分离）
4. **生产环境部署时**，在此 API 包装层上实现适当的身份验证
5. **使用 HTTPS** 在生产环境中

### TypeScript/Node.js 替代方案

如果你更喜欢使用 TypeScript，Adyen 官方提供了 Node.js SDK：

```bash
npm install @adyen/api-library
```

官方文档：https://docs.adyen.com/development-resources/libraries#javascript

### 扩展功能

当前实现包含基础的 Payments API。你可以轻松扩展以支持：

- ✅ Payments API (已实现)
- ⬜ Refunds API (退款)
- ⬜ Payouts API (付款)
- ⬜ Recurring Payments (定期支付)
- ⬜ Management API (账户管理)
- ⬜ Webhooks 处理

需要添加其他功能？欢迎在 `adyen_client.py` 中添加新方法！

### 故障排除

#### 常见错误

**401 Unauthorized**
- 检查 API Key 是否正确
- 确认 API Key 已激活并有正确的权限

**403 Forbidden**
- 检查 Merchant Account 名称是否正确
- 确认 IP 地址在允许列表中（如有配置）

**422 Validation Error**
- 检查请求参数格式
- 确认金额、货币代码等字段符合规范

### 获取帮助

- 官方文档：https://docs.adyen.com
- API Explorer：https://docs.adyen.com/api-explorer/
- Adyen 内部员工：联系你的技术团队

---

## License / 许可

This project is a personal tool for learning and development purposes only.

此项目为个人工具，仅供学习和开发使用。

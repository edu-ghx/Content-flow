import { useEffect, useState } from "react";
import { Button, Card, Form, Input, message, Space, Table, Tag } from "antd";
import { getPlatformConfigs, upsertPlatformConfig } from "../api/platformConfig";

const { TextArea } = Input;

function PlatformConfig() {
  const [form] = Form.useForm();
  const [configs, setConfigs] = useState([]);
  const [loading, setLoading] = useState(false);

  const loadConfigs = async () => {
    try {
      setLoading(true);
      const result = await getPlatformConfigs();
      setConfigs(result);
    } catch (error) {
      message.error("平台配置加载失败");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadConfigs();
  }, []);

  const handleFinish = async (values) => {
    try {
      let configJson = {};

      if (values.config_json) {
        try {
          configJson = JSON.parse(values.config_json);
        } catch {
          message.error("额外配置必须是合法 JSON");
          return;
        }
      }

      await upsertPlatformConfig({
        platform: values.platform,
        app_id: values.app_id,
        app_secret: values.app_secret,
        access_token: null,
        refresh_token: null,
        config_json: configJson,
        status: values.status || "enabled",
      });

      message.success("平台配置保存成功");
      form.resetFields();
      loadConfigs();
    } catch (error) {
      message.error("平台配置保存失败");
    }
  };

  const columns = [
    {
      title: "平台",
      dataIndex: "platform",
      render: (value) => <Tag color="blue">{value}</Tag>,
    },
    {
      title: "AppID",
      dataIndex: "app_id",
      render: (value) => value || "-",
    },
    {
      title: "AppSecret",
      dataIndex: "has_app_secret",
      render: (value) =>
        value ? <Tag color="green">已配置</Tag> : <Tag>未配置</Tag>,
    },
    {
      title: "Access Token",
      dataIndex: "has_access_token",
      render: (value) =>
        value ? <Tag color="green">已配置</Tag> : <Tag>未配置</Tag>,
    },
    {
      title: "状态",
      dataIndex: "status",
      render: (value) => (
        <Tag color={value === "enabled" ? "green" : "red"}>{value}</Tag>
      ),
    },
    {
      title: "额外配置",
      dataIndex: "config_json",
      render: (value) => (
        <pre style={{ margin: 0, whiteSpace: "pre-wrap" }}>
          {value ? JSON.stringify(value, null, 2) : "-"}
        </pre>
      ),
    },
  ];

  return (
    <div className="page">
      <div className="page-title">平台配置</div>
      <div className="page-subtitle">
        当前 Demo 使用默认用户 user_id=1。真实产品中可扩展为多用户平台账号绑定。
      </div>

      <Card className="section-card" title="新增 / 更新平台配置">
        <Form
          form={form}
          layout="vertical"
          onFinish={handleFinish}
          initialValues={{
            platform: "wechat",
            status: "enabled",
            config_json: JSON.stringify(
              {
                author: "ContentFlow",
                draft_only: true,
                default_cover_media_id: "",
              },
              null,
              2
            ),
          }}
        >
          <Form.Item
            label="平台标识"
            name="platform"
            rules={[{ required: true, message: "请输入平台标识" }]}
          >
            <Input placeholder="wechat / zhihu / bilibili / xiaohongshu" />
          </Form.Item>

          <Form.Item label="AppID" name="app_id">
            <Input placeholder="请输入平台 AppID" />
          </Form.Item>

          <Form.Item label="AppSecret" name="app_secret">
            <Input.Password placeholder="请输入平台 AppSecret" />
          </Form.Item>

          <Form.Item label="状态" name="status">
            <Input placeholder="enabled / disabled" />
          </Form.Item>

          <Form.Item label="额外配置 config_json" name="config_json">
            <TextArea rows={8} />
          </Form.Item>

          <Space>
            <Button type="primary" htmlType="submit">
              保存配置
            </Button>
            <Button onClick={loadConfigs}>刷新列表</Button>
          </Space>
        </Form>
      </Card>

      <Card className="section-card" title="已配置平台">
        <Table
          rowKey="id"
          loading={loading}
          columns={columns}
          dataSource={configs}
        />
      </Card>
    </div>
  );
}

export default PlatformConfig;
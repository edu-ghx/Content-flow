import { useNavigate } from "react-router-dom";
import { createContent } from "../api/content";
import { Button, Card, Form, Input, message } from "antd";
import { useState } from "react";

const { TextArea } = Input;

function ContentCreate() {
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleFinish = async (values) => {
    try {
      setLoading(true);
      const result = await createContent(values);
      message.success("内容创建成功");
      navigate(`/contents/${result.id}`);
    } catch (error) {
      message.error("内容创建失败，请检查后端服务");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page">
      <div className="page-title">新建内容</div>

      <Card>
        <Form layout="vertical" onFinish={handleFinish}>
          <Form.Item
            label="标题"
            name="title"
            rules={[{ required: true, message: "请输入标题" }]}
          >
            <Input placeholder="请输入原始内容标题" />
          </Form.Item>

          <Form.Item
            label="正文"
            name="body"
            rules={[{ required: true, message: "请输入正文" }]}
          >
            <TextArea rows={10} placeholder="请输入原始内容正文" />
          </Form.Item>

          <Form.Item label="标签" name="tags">
            <Input placeholder="多个标签用逗号分隔，例如：学习,效率,时间管理" />
          </Form.Item>

          <Button type="primary" htmlType="submit" loading={loading}>
            保存内容
          </Button>
        </Form>
      </Card>
    </div>
  );
}

export default ContentCreate;
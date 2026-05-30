import { useEffect, useState } from "react";
import { Card, message, Table, Tag } from "antd";
import { getPublishTasks } from "../api/publish";

function PublishTasks() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(false);

  const loadTasks = async () => {
    try {
      setLoading(true);
      const result = await getPublishTasks({ skip: 0, limit: 50 });
      setTasks(result);
    } catch (error) {
      message.error("发布记录加载失败");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadTasks();
  }, []);

  const columns = [
    {
      title: "ID",
      dataIndex: "id",
      width: 80,
      },
    {
        title: "失败原因",
        dataIndex: "error_msg",
        render: (value) => value || "-",
    },
    {
      title: "平台",
      dataIndex: "platform",
      render: (value) => <Tag color="blue">{value}</Tag>,
    },
    {
      title: "状态",
      dataIndex: "status",
      render: (value) => (
        <Tag color={value === "success" ? "green" : "red"}>{value}</Tag>
      ),
    },
    {
      title: "发布类型",
      dataIndex: "publish_type",
    },
    {
      title: "结果链接",
      dataIndex: "result_url",
      render: (value) => value || "-",
    },
    {
      title: "完成时间",
      dataIndex: "finished_at",
      render: (value) => value || "-",
    },
  ];

  return (
    <div className="page">
      <div className="page-title">发布记录</div>

      <Card>
        <Table
          rowKey="id"
          loading={loading}
          columns={columns}
          dataSource={tasks}
        />
      </Card>
    </div>
  );
}

export default PublishTasks;
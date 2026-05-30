import { useEffect, useState } from "react";
import { Button, Card, List, Space, Tag, Typography, message } from "antd";
import { useNavigate } from "react-router-dom";
import { getContents } from "../api/content";

const { Paragraph } = Typography;

function ContentList() {
  const [contents, setContents] = useState([]);
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const loadContents = async () => {
    try {
      setLoading(true);
      const result = await getContents({ skip: 0, limit: 20 });
      setContents(result);
    } catch (error) {
      message.error("内容列表加载失败");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadContents();
  }, []);

  return (
    <div className="page">
      <Space style={{ marginBottom: 20 }}>
        <div className="page-title" style={{ marginBottom: 0 }}>
          内容列表
        </div>
        <Button type="primary" onClick={() => navigate("/contents/create")}>
          新建内容
        </Button>
      </Space>

      <Card>
        <List
          loading={loading}
          dataSource={contents}
          renderItem={(item) => (
            <List.Item
              actions={[
                <Button type="link" onClick={() => navigate(`/contents/${item.id}`)}>
                  查看详情
                </Button>,
              ]}
            >
              <List.Item.Meta
                title={item.title}
                description={
                  <>
                    <Paragraph ellipsis={{ rows: 2 }}>{item.body}</Paragraph>
                    <Space>
                      <Tag color="blue">{item.status}</Tag>
                      {item.tags && <Tag>{item.tags}</Tag>}
                    </Space>
                  </>
                }
              />
            </List.Item>
          )}
        />
      </Card>
    </div>
  );
}

export default ContentList;
import { Link, Navigate, Route, Routes } from "react-router-dom";
import { Layout, Menu } from "antd";
import PlatformConfig from "./pages/PlatformConfig";
import {
  EditOutlined,
  FileTextOutlined,
  SendOutlined,
  SettingOutlined,
} from "@ant-design/icons";

import ContentCreate from "./pages/ContentCreate";
import ContentList from "./pages/ContentList";
import ContentDetail from "./pages/ContentDetail";
import PublishTasks from "./pages/PublishTasks";

const { Header, Content, Sider } = Layout;

function App() {
  const menuItems = [
    {
      key: "/contents",
      icon: <FileTextOutlined />,
      label: <Link to="/contents">内容列表</Link>,
    },
    {
    key: "/platform-config",
    icon: <SettingOutlined />,
    label: <Link to="/platform-config">平台配置</Link>,
    },
    {
      key: "/contents/create",
      icon: <EditOutlined />,
      label: <Link to="/contents/create">新建内容</Link>,
    },
    {
      key: "/publish/tasks",
      icon: <SendOutlined />,
      label: <Link to="/publish/tasks">发布记录</Link>,
    },
  ];

  return (
    <Layout style={{ minHeight: "100vh" }}>
      <Header
        style={{
          color: "#fff",
          fontSize: 20,
          fontWeight: 700,
        }}
      >
        ContentFlow 多平台智能内容发布工具
      </Header>

      <Layout>
        <Sider width={220} theme="light">
          <Menu mode="inline" defaultSelectedKeys={["/contents"]} items={menuItems} />
        </Sider>

        <Content>
          <Routes>
            <Route path="/" element={<Navigate to="/contents" />} />
            <Route path="/contents" element={<ContentList />} />
            <Route path="/contents/create" element={<ContentCreate />} />
            <Route path="/contents/:id" element={<ContentDetail />} />
            <Route path="/publish/tasks" element={<PublishTasks />} />
            <Route path="/platform-config" element={<PlatformConfig />} />
          </Routes>
        </Content>
      </Layout>
    </Layout>
  );
}

export default App;
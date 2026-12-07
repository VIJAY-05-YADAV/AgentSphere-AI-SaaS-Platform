import './globals.css'; import type {Metadata} from 'next';
export const metadata:Metadata={title:'AgentSphere — AI Operations Platform',description:'Multi-tenant AI agent, knowledge and workflow automation platform'};
export default function RootLayout({children}:{children:React.ReactNode}){return <html lang="en"><body>{children}</body></html>}

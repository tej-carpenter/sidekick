
import { useState, useEffect } from 'react';
import { useNavigate, useParams } from "react-router-dom";
import { api } from '@/lib/api';
import DocViewer, { DocViewerRenderers } from '@cyntler/react-doc-viewer';
import '@cyntler/react-doc-viewer/dist/index.css';

export default function DocumentViewerPage() {
  const params = useParams();
  const router = useNavigate();
  const id = params.id as string;
  const [document, setDocument] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [token, setToken] = useState<string | null>(null);

  useEffect(() => {
    const fetchDocument = async () => {
      try {
        const storedToken = localStorage.getItem('token');
        setToken(storedToken);
        const response = await api.get(`/documents/${id}`);
        setDocument(response.data);
      } catch (err: any) {
        setError(err.response?.data?.detail || 'Failed to load document metadata');
      } finally {
        setLoading(false);
      }
    };
    fetchDocument();
  }, [id]);

  if (loading) {
    return (
      <div className="flex h-full items-center justify-center">
        <div className="h-8 w-8 animate-spin rounded-full border-4 border-primary border-t-transparent"></div>
      </div>
    );
  }

  if (error || !document) {
    return (
      <div className="flex h-full flex-col items-center justify-center text-center p-6">
        <h2 className="text-xl font-semibold text-red-500 mb-2">Error Loading Document</h2>
        <p className="text-gray-400 mb-4">{error}</p>
        <button 
          onClick={() => router('/knowledge')}
          className="px-4 py-2 bg-gray-800 text-white rounded hover:bg-gray-700"
        >
          Back to Knowledge Base
        </button>
      </div>
    );
  }

  const fileUrl = `${import.meta.env.VITE_API_URL || 'http://localhost:3000/api/v1'}/documents/${id}/view`;
  
  // We need to pass the token manually via headers for the DocViewer 
  // if it attempts to fetch directly, but @cyntler/react-doc-viewer uses standard requests
  const docs = [
    { 
      uri: fileUrl,
      fileType: document.file_type,
      fileName: document.filename
    }
  ];

  return (
    <div className="flex flex-col h-[calc(100vh-100px)] p-6 pt-0">
      <div className="flex items-center justify-between mb-4">
        <div>
          <div className="flex items-center gap-3">
             <h1 className="text-2xl font-bold text-white">{document.filename}</h1>
             {document.classification && (
               <span className="text-xs text-indigo-400 bg-indigo-500/10 px-2 py-1 rounded-md">{document.classification}</span>
             )}
          </div>
          <p className="text-sm text-gray-400 mt-1">Uploaded {new Date(document.created_at).toLocaleDateString()}</p>
        </div>
        <div className="flex gap-2">
          <button
            onClick={() => {
              const link = window.document.createElement('a');
              link.href = fileUrl;
              link.target = '_blank';
              link.download = document.filename;
              link.click();
            }}
            className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded font-medium"
          >
            Download
          </button>
          <button
            onClick={() => router('/knowledge')}
            className="px-4 py-2 bg-gray-700 hover:bg-gray-600 text-white rounded font-medium"
          >
            Close
          </button>
        </div>
      </div>
      
      <div className="flex-1 bg-white rounded-lg overflow-hidden border border-gray-700">
        <DocViewer 
          documents={docs} 
          pluginRenderers={DocViewerRenderers} 
          prefetchMethod="GET"
          requestHeaders={{
            Authorization: `Bearer ${token}`
          }}
          config={{
            header: {
              disableHeader: true,
              disableFileName: true,
              retainURLParams: false
            }
          }}
          style={{ width: '100%', height: '100%' }}
        />
      </div>
    </div>
  );
}

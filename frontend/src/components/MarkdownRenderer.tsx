
import React from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

interface MarkdownRendererProps {
  content: string;
  className?: string;
}

export function MarkdownRenderer({ content, className = "" }: MarkdownRendererProps) {
  return (
    <div className={`prose prose-slate prose-invert max-w-none ${className}`}>
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          h1: ({ node, ...props }) => <h1 className="text-2xl font-bold mt-6 mb-4 text-white border-b border-slate-700 pb-2" {...props} />,
          h2: ({ node, ...props }) => <h2 className="text-xl font-semibold mt-5 mb-3 text-indigo-400" {...props} />,
          h3: ({ node, ...props }) => <h3 className="text-lg font-medium mt-4 mb-2 text-slate-200" {...props} />,
          p: ({ node, ...props }) => <p className="mb-4 text-slate-300 leading-relaxed" {...props} />,
          ul: ({ node, ...props }) => <ul className="list-disc pl-6 mb-4 space-y-2 text-slate-300 marker:text-indigo-500" {...props} />,
          ol: ({ node, ...props }) => <ol className="list-decimal pl-6 mb-4 space-y-2 text-slate-300 marker:text-indigo-500" {...props} />,
          li: ({ node, ...props }) => <li className="pl-1" {...props} />,
          a: ({ node, ...props }) => <a className="text-indigo-400 hover:text-indigo-300 underline decoration-indigo-500/30 hover:decoration-indigo-400 transition-colors" target="_blank" rel="noopener noreferrer" {...props} />,
          blockquote: ({ node, ...props }) => <blockquote className="border-l-4 border-indigo-500 pl-4 py-1 italic text-slate-400 bg-slate-800/30 rounded-r-lg my-4" {...props} />,
          code: ({ node, inline, ...props }: any) => 
            inline 
              ? <code className="bg-slate-800 text-indigo-300 px-1.5 py-0.5 rounded-md text-sm font-mono border border-slate-700" {...props} />
              : <div className="rounded-xl overflow-hidden my-4 border border-slate-700 bg-slate-900 shadow-lg">
                  <div className="flex items-center px-4 py-2 border-b border-slate-800 bg-slate-800/50">
                    <div className="flex space-x-2">
                      <div className="w-3 h-3 rounded-full bg-red-500/80"></div>
                      <div className="w-3 h-3 rounded-full bg-yellow-500/80"></div>
                      <div className="w-3 h-3 rounded-full bg-green-500/80"></div>
                    </div>
                  </div>
                  <pre className="p-4 overflow-x-auto text-sm font-mono text-slate-300">
                    <code {...props} />
                  </pre>
                </div>,
          table: ({ node, ...props }) => (
            <div className="overflow-x-auto my-6 rounded-xl border border-slate-700">
              <table className="w-full text-left border-collapse bg-slate-900" {...props} />
            </div>
          ),
          th: ({ node, ...props }) => <th className="border-b border-slate-700 bg-slate-800/80 px-4 py-3 font-semibold text-slate-200" {...props} />,
          td: ({ node, ...props }) => <td className="border-b border-slate-800 px-4 py-3 text-slate-300" {...props} />,
          hr: ({ node, ...props }) => <hr className="my-8 border-slate-700/50" {...props} />,
        }}
      >
        {content}
      </ReactMarkdown>
    </div>
  );
}

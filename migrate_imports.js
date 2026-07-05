const fs = require('fs');
const path = require('path');

function walkDir(dir, callback) {
    fs.readdirSync(dir).forEach(f => {
        let dirPath = path.join(dir, f);
        let isDirectory = fs.statSync(dirPath).isDirectory();
        isDirectory ? walkDir(dirPath, callback) : callback(dirPath);
    });
}

walkDir(path.join(__dirname, 'frontend-new/src'), function(filePath) {
    if (filePath.endsWith('.tsx') || filePath.endsWith('.ts')) {
        let content = fs.readFileSync(filePath, 'utf8');
        let modified = false;

        // Remove "use client"
        if (content.includes('"use client"') || content.includes("'use client'")) {
            content = content.replace(/['"]use client['"];?\n?/g, '');
            modified = true;
        }

        // next/link -> react-router-dom Link
        if (content.includes('next/link')) {
            content = content.replace(/import Link from ['"]next\/link['"];?/g, 'import { Link } from "react-router-dom";');
            modified = true;
        }

        // next/navigation
        if (content.includes('next/navigation')) {
            let importsToExtract = [];
            let reactRouterImports = [];
            
            if (content.includes('useRouter')) {
                content = content.replace(/useRouter\(\)/g, 'useNavigate()');
                reactRouterImports.push('useNavigate');
            }
            if (content.includes('usePathname')) {
                content = content.replace(/usePathname\(\)/g, 'useLocation().pathname');
                reactRouterImports.push('useLocation');
            }
            if (content.includes('useParams')) {
                reactRouterImports.push('useParams');
            }

            if (reactRouterImports.length > 0) {
                // remove next/navigation import
                content = content.replace(/import\s+{([^}]+)}\s+from\s+['"]next\/navigation['"];?/g, (match, p1) => {
                    return `import { ${[...new Set(reactRouterImports)].join(', ')} } from "react-router-dom";`;
                });
                modified = true;
            }
        }
        
        // next/image -> standard img
        if (content.includes('next/image')) {
            content = content.replace(/import Image from ['"]next\/image['"];?/g, '');
            content = content.replace(/<Image([^>]*)>/g, (match, p1) => {
                let p = p1.replace(/priority/g, ''); // Remove Next.js specific props
                return `<img${p}>`;
            });
            modified = true;
        }

        if (modified) {
            fs.writeFileSync(filePath, content, 'utf8');
            console.log(`Updated ${filePath}`);
        }
    }
});

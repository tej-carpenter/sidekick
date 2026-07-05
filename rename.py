import os

replacements = {
    'sidekick.py': 'sidekick.py',
    'sidekick.py': 'sidekick.py',
    'app.schemas.sidekick': 'app.schemas.sidekick',
    '/sidekick/chat': '/sidekick/chat',
    'prefix="/sidekick"': 'prefix="/sidekick"',
    'tags=["sidekick"]': 'tags=["sidekick"]',
    'sidekick.router': 'sidekick.router',
    'auth, users, documents, sidekick, roadmaps': 'auth, users, documents, sidekick, roadmaps',
    'Chat with Sidekick': 'Chat with Sidekick',
    'Sidekick': 'Sidekick',
    'AI Assistant': 'AI Assistant',
    'AI assistant': 'AI assistant',
    'Sidekick': 'Sidekick',
    'Platform': 'Platform',
    'SidekickWidget': 'SidekickWidget',
    'Chat with Sidekick': 'Chat with Sidekick',
    'href="/sidekick"': 'href="/sidekick"',
    '/sidekick': '/sidekick',
    'Ask Sidekick': 'Ask Sidekick',
    'Go to Sidekick': 'Go to Sidekick',
    'name: "Sidekick"': 'name: "Sidekick"',
    'chat_with_sidekick': 'chat_with_sidekick',
    'from app.api.routes import auth, users, documents, sidekick, roadmaps, insights, diagnostics': 'from app.api.routes import auth, users, documents, sidekick, roadmaps, insights, diagnostics',
    'SIDEKICK': 'SIDEKICK',
    'generate response from Sidekick': 'generate response from Sidekick',
    'Sidekick is updated': 'Sidekick is updated',
    'SidekickPage': 'SidekickPage'
}

def replace_in_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        for k, v in replacements.items():
            content = content.replace(k, v)
            
        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f'Updated {filepath}')
    except Exception as e:
        pass

for root, dirs, files in os.walk('e:/projects/sidekick 2'):
    if '.git' in root or 'node_modules' in root or '__pycache__' in root or '.next' in root:
        continue
    for file in files:
        if file.endswith(('.ts', '.tsx', '.py', '.js', '.jsx', '.html', '.css', '.json')):
            replace_in_file(os.path.join(root, file))
print('Done.')

// Bankruptcy Assistant - Frontend Logic

class ChatApp {
    constructor() {
        this.chatMessages = document.getElementById('chatMessages');
        this.messageInput = document.getElementById('messageInput');
        this.sendBtn = document.getElementById('sendBtn');
        this.typingIndicator = document.getElementById('typingIndicator');
        this.quickBtns = document.querySelectorAll('.quick-btn');

        this.init();
    }

    init() {
        // Event listeners
        this.sendBtn.addEventListener('click', () => this.sendMessage());
        this.messageInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });
        this.messageInput.addEventListener('input', () => this.adjustTextareaHeight());

        // Quick action buttons
        this.quickBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                const topic = btn.dataset.topic;
                const prompts = {
                    'children': 'Клиент боится, что из-за долгов заберут детей',
                    'property': 'У клиента единственное жильё, он переживает что его продадут',
                    'collectors': 'Клиента замучали коллекторы, звонят родственникам',
                    'business': 'У клиента было ИП, есть долги по налогам и кредитам',
                    'price': 'Клиент спрашивает точную стоимость процедуры',
                    'guarantees': 'Какие гарантии мы даём? Клиент боится что ничего не получится',
                    'mortgage': 'У клиента ипотека, боится потерять квартиру',
                    'mfc': 'Клиент спрашивает про бесплатное банкротство через МФЦ',
                    'income': 'У клиента высокий доход, но всё равно не справляется',
                    'car': 'Клиент боится что заберут машину, она нужна для работы',
                };
                const message = prompts[topic] || topic;
                this.messageInput.value = message;
                this.adjustTextareaHeight();
                this.messageInput.focus();
            });
        });
    }

    async sendMessage() {
        const message = this.messageInput.value.trim();
        if (!message) return;

        // Disable input while processing
        this.setInputEnabled(false);

        // Add user message to chat
        this.addMessage(message, 'user');
        this.messageInput.value = '';
        this.adjustTextareaHeight();

        // Show typing indicator
        this.showTyping();

        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message }),
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();

            // Hide typing, show response
            this.hideTyping();
            this.addMessage(data.response, 'assistant');

        } catch (error) {
            this.hideTyping();
            this.addMessage(
                '⚠️ Ошибка соединения с сервером. Проверьте, запущен ли сервер и попробуйте снова.',
                'assistant',
                true
            );
            console.error('Error:', error);
        } finally {
            this.setInputEnabled(true);
            this.messageInput.focus();
        }
    }

    addMessage(text, role, isError = false) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${role}`;

        const avatar = role === 'assistant' ? '🤖' : '👤';
        const formattedText = this.formatMessage(text);

        messageDiv.innerHTML = `
            <div class="message-avatar">${avatar}</div>
            <div class="message-content ${isError ? 'error' : ''}">${formattedText}</div>
        `;

        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();
    }

    formatMessage(text) {
        // Convert **bold** to <strong>
        text = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');

        // Convert numbered lists
        text = text.replace(/^\d+\.\s(.+)$/gm, '<li>$1</li>');
        text = text.replace(/(<li>.*<\/li>\n?)+/g, '<ol>$&</ol>');

        // Convert bullet points
        text = text.replace(/^[-•]\s(.+)$/gm, '<li>$1</li>');

        // Clean up empty lists
        text = text.replace(/<ol>\s*<\/ol>/g, '');

        // Line breaks
        text = text.replace(/\n\n/g, '</p><p>');
        text = text.replace(/\n/g, '<br>');
        text = '<p>' + text + '</p>';

        // Clean empty paragraphs
        text = text.replace(/<p>\s*<\/p>/g, '');
        text = text.replace(/<p><br><\/p>/g, '');

        return text;
    }

    showTyping() {
        this.typingIndicator.style.display = 'flex';
        this.scrollToBottom();
    }

    hideTyping() {
        this.typingIndicator.style.display = 'none';
    }

    setInputEnabled(enabled) {
        this.messageInput.disabled = !enabled;
        this.sendBtn.disabled = !enabled;
    }

    adjustTextareaHeight() {
        this.messageInput.style.height = 'auto';
        this.messageInput.style.height = Math.min(this.messageInput.scrollHeight, 120) + 'px';
    }

    scrollToBottom() {
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    new ChatApp();
});
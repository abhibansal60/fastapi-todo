# FastAPI Todo Frontend

A modern React + TypeScript frontend for the FastAPI Todo application, built with Vite and styled with Tailwind CSS.

## Features

- ⚡ **Vite** - Lightning fast development server
- ⚛️ **React 18** with TypeScript
- 🎨 **Tailwind CSS** with custom design system
- 📱 **Responsive Design** - Works on desktop and mobile
- 🎯 **Modern UI Components** - Custom component library inspired by shadcn/ui
- 🔄 **Real-time API Integration** - Connects to FastAPI backend
- ✅ **Complete CRUD Operations** - Create, read, update, delete todos
- 🎛️ **Filter System** - View all, pending, or completed todos
- ⚡ **Optimistic Updates** - Instant UI feedback

## Tech Stack

- **Frontend Framework**: React 18 with TypeScript
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **UI Components**: Custom components with radix-ui primitives
- **State Management**: React hooks (useState, useEffect)
- **API Client**: Native fetch API
- **Development**: Hot module replacement with Vite

## Getting Started

### Prerequisites

- Node.js 18+ and npm
- FastAPI backend running on `http://localhost:8000`

### Installation

```bash
# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will be available at `http://localhost:5173`

### Build for Production

```bash
# Build for production
npm run build

# Preview production build
npm run preview
```

## API Integration

The frontend connects to the FastAPI backend via REST APIs:

- **GET** `/api/v1/todos/` - List todos with pagination
- **POST** `/api/v1/todos/` - Create new todo
- **PUT** `/api/v1/todos/{id}` - Update todo
- **DELETE** `/api/v1/todos/{id}` - Delete todo
- **GET** `/api/v1/todos/status/completed` - Get completed todos
- **GET** `/api/v1/todos/status/pending` - Get pending todos

## Component Structure

```
src/
├── components/
│   ├── ui/              # Reusable UI components
│   │   ├── button.tsx
│   │   ├── card.tsx
│   │   ├── checkbox.tsx
│   │   └── input.tsx
│   ├── TodoForm.tsx     # Create new todos
│   ├── TodoItem.tsx     # Individual todo item
│   └── TodoList.tsx     # Main todo list container
├── lib/
│   ├── api.ts           # API client functions
│   └── utils.ts         # Utility functions
├── types/
│   └── todo.ts          # TypeScript type definitions
└── App.tsx              # Main application component
```

## Features

### Todo Management
- ✅ Create todos with title and optional description
- ✅ Mark todos as complete/incomplete
- ✅ Edit todos inline
- ✅ Delete todos
- ✅ View creation and update timestamps

### Filtering
- 🎯 View all todos
- 📋 View pending todos only
- ✅ View completed todos only
- 📊 See counts for each category

### UI/UX
- 🎨 Modern, clean design
- 📱 Fully responsive
- ⚡ Fast and smooth interactions
- 🔄 Loading states and error handling
- 💬 User-friendly feedback messages

## Development

The project follows modern React development practices:

- **TypeScript** for type safety
- **Custom hooks** for state management
- **Error boundaries** for error handling
- **Responsive design** with mobile-first approach
- **Accessible components** following best practices
import type { Todo, TodoCreate, TodoUpdate } from '@/types/todo';

const API_BASE_URL = 'http://localhost:8000';

interface TodoListResponse {
  todos: Todo[];
  total: number;
}

class TodoAPI {
  private async request<T>(endpoint: string, options?: RequestInit): Promise<T> {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
      headers: {
        'Content-Type': 'application/json',
        ...options?.headers,
      },
      ...options,
    });

    if (!response.ok) {
      throw new Error(`API Error: ${response.status} ${response.statusText}`);
    }

    return response.json();
  }

  async getTodos(): Promise<TodoListResponse> {
    return this.request<TodoListResponse>('/api/v1/todos');
  }

  async getCompletedTodos(): Promise<TodoListResponse> {
    return this.request<TodoListResponse>('/api/v1/todos?completed=true');
  }

  async getPendingTodos(): Promise<TodoListResponse> {
    return this.request<TodoListResponse>('/api/v1/todos?completed=false');
  }

  async createTodo(todo: TodoCreate): Promise<Todo> {
    return this.request<Todo>('/api/v1/todos', {
      method: 'POST',
      body: JSON.stringify(todo),
    });
  }

  async updateTodo(id: number, updates: TodoUpdate): Promise<Todo> {
    return this.request<Todo>(`/api/v1/todos/${id}`, {
      method: 'PUT',
      body: JSON.stringify(updates),
    });
  }

  async deleteTodo(id: number): Promise<void> {
    return this.request<void>(`/api/v1/todos/${id}`, {
      method: 'DELETE',
    });
  }
}

export const todoApi = new TodoAPI();
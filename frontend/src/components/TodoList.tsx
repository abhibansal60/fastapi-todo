import React, { useState, useEffect } from 'react';
import type { Todo, TodoCreate, TodoUpdate } from '@/types/todo';
import { todoApi } from '@/api';
import { TodoItem } from './TodoItem';
import { TodoForm } from './TodoForm';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';

type FilterType = 'all' | 'pending' | 'completed';

export const TodoList: React.FC = () => {
  const [todos, setTodos] = useState<Todo[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [filter, setFilter] = useState<FilterType>('all');
  const [isCreating, setIsCreating] = useState(false);

  const loadTodos = async () => {
    try {
      setLoading(true);
      setError(null);
      
      let response;
      switch (filter) {
        case 'completed':
          response = await todoApi.getCompletedTodos();
          break;
        case 'pending':
          response = await todoApi.getPendingTodos();
          break;
        default:
          response = await todoApi.getTodos();
      }
      
      setTodos(response?.todos || []);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load todos');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadTodos();
  }, [filter]);

  const handleCreateTodo = async (todoData: TodoCreate) => {
    try {
      setIsCreating(true);
      const newTodo = await todoApi.createTodo(todoData);
      setTodos(prev => [newTodo, ...(prev || [])]);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create todo');
    } finally {
      setIsCreating(false);
    }
  };

  const handleUpdateTodo = async (id: number, updates: TodoUpdate) => {
    try {
      const updatedTodo = await todoApi.updateTodo(id, updates);
      setTodos(prev => (prev || []).map(todo => 
        todo.id === id ? updatedTodo : todo
      ));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update todo');
    }
  };

  const handleDeleteTodo = async (id: number) => {
    try {
      await todoApi.deleteTodo(id);
      setTodos(prev => (prev || []).filter(todo => todo.id !== id));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete todo');
    }
  };

  const completedCount = todos?.filter(todo => todo.completed)?.length || 0;
  const pendingCount = todos?.filter(todo => !todo.completed)?.length || 0;

  if (loading) {
    return (
      <div className="flex justify-center items-center min-h-64">
        <p className="text-muted-foreground">Loading todos...</p>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto p-4 space-y-6">
      <div className="text-center">
        <h1 className="text-3xl font-bold mb-2">Todo List</h1>
        <p className="text-muted-foreground">
          {pendingCount} pending, {completedCount} completed
        </p>
      </div>

      <TodoForm onSubmit={handleCreateTodo} isLoading={isCreating} />

      {error && (
        <Card className="border-destructive">
          <CardContent className="p-4">
            <p className="text-destructive">{error}</p>
            <Button 
              variant="outline" 
              size="sm" 
              onClick={loadTodos}
              className="mt-2"
            >
              Retry
            </Button>
          </CardContent>
        </Card>
      )}

      <Card>
        <CardHeader>
          <CardTitle className="flex justify-between items-center">
            <span>Todos ({todos?.length || 0})</span>
            <div className="flex gap-2">
              <Button
                variant={filter === 'all' ? 'default' : 'outline'}
                size="sm"
                onClick={() => setFilter('all')}
              >
                All
              </Button>
              <Button
                variant={filter === 'pending' ? 'default' : 'outline'}
                size="sm"
                onClick={() => setFilter('pending')}
              >
                Pending ({pendingCount})
              </Button>
              <Button
                variant={filter === 'completed' ? 'default' : 'outline'}
                size="sm"
                onClick={() => setFilter('completed')}
              >
                Completed ({completedCount})
              </Button>
            </div>
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          {(todos?.length || 0) === 0 ? (
            <p className="text-center text-muted-foreground py-8">
              {filter === 'all' 
                ? 'No todos yet. Add one above!'
                : `No ${filter} todos found.`
              }
            </p>
          ) : (
            todos?.map(todo => (
              <TodoItem
                key={todo.id}
                todo={todo}
                onUpdate={handleUpdateTodo}
                onDelete={handleDeleteTodo}
              />
            ))
          )}
        </CardContent>
      </Card>
    </div>
  );
};
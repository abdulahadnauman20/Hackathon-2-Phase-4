'use client';

import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { TaskForm } from './task-form';
import { Task } from '@/types';
import { PenSquare } from 'lucide-react';

interface EditTaskDialogProps {
  task: Task;
  onTaskUpdated: () => void;
  onUpdateTask?: (taskId: number, data: { title: string; description?: string; completed?: boolean }) => Promise<void>;
  /** Controlled mode: when provided, dialog opens programmatically */
  open?: boolean;
  onOpenChange?: (open: boolean) => void;
  /** When true, renders trigger button (for use inside TaskCard) */
  showTrigger?: boolean;
}

export function EditTaskDialog({ task, onTaskUpdated, onUpdateTask, open: controlledOpen, onOpenChange: controlledOnOpenChange, showTrigger = true }: EditTaskDialogProps) {
  const [internalOpen, setInternalOpen] = useState(false);
  const isControlled = controlledOpen !== undefined;
  const open = isControlled ? controlledOpen : internalOpen;
  const setOpen = isControlled ? (controlledOnOpenChange ?? (() => {})) : setInternalOpen;

  const handleTaskUpdated = async (data: { title: string; description?: string; completed?: boolean }) => {
    if (onUpdateTask) {
      await onUpdateTask(task.id, data);
    }
    onTaskUpdated();
    setOpen(false);
  };

  return (
    <Dialog open={open} onOpenChange={setOpen}>
      {showTrigger && !isControlled && (
        <DialogTrigger asChild>
          <Button variant="ghost" size="icon">
            <PenSquare className="h-4 w-4" />
          </Button>
        </DialogTrigger>
      )}
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Edit Task</DialogTitle>
        </DialogHeader>
        <TaskForm task={task} onSubmit={handleTaskUpdated} />
      </DialogContent>
    </Dialog>
  );
}
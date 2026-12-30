from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title='Homework API')

# list with all homeworks (cleared after restart)
homeworks = []


class Homework(BaseModel):
    subject: str
    task: str
    deadline: str


# show all homeworks
@app.get('/homeworks')
def get_homeworks():
    return homeworks


# add new homework
@app.post('/homeworks')
def add_homework(homework: Homework):
    new_homework = {
        'id': len(homeworks) + 1,
        'subject': homework.subject,
        'task': homework.task,
        'deadline': homework.deadline,
        'done': False
    }
    homeworks.append(new_homework)
    return new_homework


# mark homework as done
@app.put('/homeworks/{id}/done')
def done_homework(id: int):
    for homework in homeworks:
        if homework['id'] == id:
            homework['done'] = True
            return homework
    raise HTTPException(status_code=404, detail='Homework not found')


import uuid
from datetime import datetime, timezone

from app.utility.base_object import BaseObject


class Campaign(BaseObject):

    STATUSES = {
        'draft',
        'planned',
        'approved',
        'running',
        'completed',
        'cancelled'
    }

    def __init__(
        self,
        name,
        description='',
        objective='',
        scope='',
        adversary_id=None,
        status='draft',
        campaign_id=None
    ):
        super().__init__()

        if not isinstance(name, str) or not name.strip():
            raise ValueError('Campaign name is required')

        if status not in self.STATUSES:
            raise ValueError('Invalid campaign status')

        self.id = campaign_id or str(uuid.uuid4())
        self.name = name.strip()
        self.description = description.strip()
        self.objective = objective.strip()
        self.scope = scope.strip()
        self.adversary_id = adversary_id
        self.status = status

        now = self._timestamp()
        self.created_at = now
        self.updated_at = now

    @staticmethod
    def _timestamp():
        return datetime.now(timezone.utc).replace(
            microsecond=0
        ).isoformat()

    @property
    def unique(self):
        return self.id

    @property
    def display(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'objective': self.objective,
            'scope': self.scope,
            'adversary_id': self.adversary_id,
            'status': self.status,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def update_campaign(self, **fields):
        allowed_fields = {
            'name',
            'description',
            'objective',
            'scope',
            'adversary_id',
            'status'
        }

        for field, value in fields.items():
            if field not in allowed_fields:
                raise ValueError(
                    f'Field not allowed: {field}'
                )

            if field == 'name':
                if not isinstance(value, str) or not value.strip():
                    raise ValueError('Campaign name is required')
                value = value.strip()

            if field == 'status' and value not in self.STATUSES:
                raise ValueError('Invalid campaign status')

            if field in {
                'description',
                'objective',
                'scope'
            }:
                if not isinstance(value, str):
                    raise ValueError(f'{field} must be a string')
                value = value.strip()

            setattr(self, field, value)

        self.updated_at = self._timestamp()

    def store(self, ram):
        campaigns = ram.setdefault('campaigns', [])

        existing = self.retrieve(campaigns, self.unique)

        if existing:
            existing.name = self.name
            existing.description = self.description
            existing.objective = self.objective
            existing.scope = self.scope
            existing.adversary_id = self.adversary_id
            existing.status = self.status
            existing.created_at = self.created_at
            existing.updated_at = self.updated_at
            return existing

        campaigns.append(self)
        return self

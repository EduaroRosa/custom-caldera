
import json

from aiohttp import web
from aiohttp_jinja2 import template

from app.service.auth_svc import (
    for_all_public_methods,
    check_authorization
)

from plugins.custom_campaign.app.c_campaign import Campaign


@for_all_public_methods(check_authorization)
class CampaignService:

    def __init__(self, services):
        self.services = services
        self.auth_svc = services.get('auth_svc')
        self.data_svc = services.get('data_svc')

    @template('custom_campaign.html')
    async def splash(self, request):
        campaigns = await self.data_svc.locate('campaigns')

        return {
            'campaigns': [
                campaign.display for campaign in campaigns
            ]
        }

    async def list_campaigns(self, request):
        campaigns = await self.data_svc.locate('campaigns')

        return web.json_response({
            'campaigns': [
                campaign.display for campaign in campaigns
            ]
        })

    async def get_campaign(self, request):
        campaign_id = request.match_info.get('campaign_id')

        campaigns = await self.data_svc.locate(
            'campaigns',
            match={'id': campaign_id}
        )

        if not campaigns:
            raise web.HTTPNotFound(
                text='Campaign not found'
            )

        return web.json_response(campaigns[0].display)

    async def create_campaign(self, request):
        try:
            data = await request.json()
        except (json.JSONDecodeError, ValueError):
            raise web.HTTPBadRequest(
                text='Invalid JSON'
            )

        if not isinstance(data, dict):
            raise web.HTTPBadRequest(
                text='Invalid campaign data'
            )

        try:
            campaign = Campaign(
                name=data.get('name'),
                description=data.get('description', ''),
                objective=data.get('objective', ''),
                scope=data.get('scope', ''),
                adversary_id=data.get('adversary_id'),
                status='draft'
            )
        except (ValueError, AttributeError):
            raise web.HTTPBadRequest(
                text='Invalid campaign data'
            )

        await self.data_svc.store(campaign)

        return web.json_response(
            campaign.display,
            status=201
        )

    async def update_campaign(self, request):
        campaign_id = request.match_info.get('campaign_id')

        campaigns = await self.data_svc.locate(
            'campaigns',
            match={'id': campaign_id}
        )

        if not campaigns:
            raise web.HTTPNotFound(
                text='Campaign not found'
            )

        try:
            data = await request.json()

            if not isinstance(data, dict):
                raise ValueError('Invalid campaign data')

            campaigns[0].update_campaign(**data)

        except (json.JSONDecodeError, ValueError, TypeError):
            raise web.HTTPBadRequest(
                text='Invalid campaign update'
            )

        await self.data_svc.store(campaigns[0])

        return web.json_response(campaigns[0].display)

    async def delete_campaign(self, request):
        campaign_id = request.match_info.get('campaign_id')

        campaigns = await self.data_svc.locate(
            'campaigns',
            match={'id': campaign_id}
        )

        if not campaigns:
            raise web.HTTPNotFound(
                text='Campaign not found'
            )

        await self.data_svc.remove(
            'campaigns',
            match={'id': campaign_id}
        )

        return web.json_response({
            'message': 'Campaign deleted'
        })

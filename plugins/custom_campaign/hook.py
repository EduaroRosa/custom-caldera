
from app.utility.base_world import BaseWorld

from plugins.custom_campaign.app.campaign_svc import CampaignService


name = 'Custom Campaign'
description = 'Plan and manage adversary emulation campaigns'
address = '/plugin/custom_campaign/gui'
access = BaseWorld.Access.APP


async def enable(services):

    data_svc = services.get('data_svc')
    app_svc = services.get('app_svc')

    # Inicializa a coleção de campanhas
    await data_svc.apply('campaigns')

    # Inicializa o serviço
    campaign_svc = CampaignService(services)

    # Aplicação web do CALDERA
    app = app_svc.application

    # Interface principal
    app.router.add_route(
        'GET',
        '/plugin/custom_campaign/gui',
        campaign_svc.splash
    )

    # Listagem
    app.router.add_route(
        'GET',
        '/plugin/custom_campaign/campaigns',
        campaign_svc.list_campaigns
    )

    # Consulta individual
    app.router.add_route(
        'GET',
        '/plugin/custom_campaign/campaigns/{campaign_id}',
        campaign_svc.get_campaign
    )

    # Criação
    app.router.add_route(
        'POST',
        '/plugin/custom_campaign/campaigns',
        campaign_svc.create_campaign
    )

    # Atualização
    app.router.add_route(
        'PUT',
        '/plugin/custom_campaign/campaigns/{campaign_id}',
        campaign_svc.update_campaign
    )

    # Exclusão
    app.router.add_route(
        'DELETE',
        '/plugin/custom_campaign/campaigns/{campaign_id}',
        campaign_svc.delete_campaign
    )

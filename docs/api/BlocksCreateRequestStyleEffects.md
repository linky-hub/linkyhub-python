# BlocksCreateRequestStyleEffects

Effects per part of this block: block, title, item, icon, media, button, value, avatar, name, bio, social. Each is a list of { kind, trigger, duration, delay, intensity, easing, repeat, direction, color }. Replaces the page defaults for the targets it sets; see Design → Effects.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**block** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**title** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**item** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**icon** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**media** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**button** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**value** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**avatar** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**name** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**bio** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**tagline** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**social** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**surface** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**input** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**divider** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**header** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**footer** | [**List[BlocksCreateRequestStyleEffectsBlockInner]**](BlocksCreateRequestStyleEffectsBlockInner.md) |  | [optional] 
**controls** | **bool** | Also apply these effects to built-in controls (carousel arrows, video overlays, close and skip buttons; elements with data-lh-ui). Default: creator content only. | [optional] 
**inherit** | **bool** | Sections: also apply these part effects to the blocks inside (a nested block that sets its own wins). Default: the section&#39;s own parts only. | [optional] 

## Example

```python
from linkyhub_api.models.blocks_create_request_style_effects import BlocksCreateRequestStyleEffects

# TODO update the JSON string below
json = "{}"
# create an instance of BlocksCreateRequestStyleEffects from a JSON string
blocks_create_request_style_effects_instance = BlocksCreateRequestStyleEffects.from_json(json)
# print the JSON string representation of the object
print(BlocksCreateRequestStyleEffects.to_json())

# convert the object into a dict
blocks_create_request_style_effects_dict = blocks_create_request_style_effects_instance.to_dict()
# create an instance of BlocksCreateRequestStyleEffects from a dict
blocks_create_request_style_effects_from_dict = BlocksCreateRequestStyleEffects.from_dict(blocks_create_request_style_effects_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



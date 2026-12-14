# PagesThemeRequestThemeMotionEffectsDefaults

Page-wide effects per target, e.g. { \"button\": [{ \"kind\": \"shine\" }] }; replaces the preset for the targets it sets.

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
from linkyhub_api.models.pages_theme_request_theme_motion_effects_defaults import PagesThemeRequestThemeMotionEffectsDefaults

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeMotionEffectsDefaults from a JSON string
pages_theme_request_theme_motion_effects_defaults_instance = PagesThemeRequestThemeMotionEffectsDefaults.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeMotionEffectsDefaults.to_json())

# convert the object into a dict
pages_theme_request_theme_motion_effects_defaults_dict = pages_theme_request_theme_motion_effects_defaults_instance.to_dict()
# create an instance of PagesThemeRequestThemeMotionEffectsDefaults from a dict
pages_theme_request_theme_motion_effects_defaults_from_dict = PagesThemeRequestThemeMotionEffectsDefaults.from_dict(pages_theme_request_theme_motion_effects_defaults_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



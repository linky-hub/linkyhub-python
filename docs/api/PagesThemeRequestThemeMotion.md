# PagesThemeRequestThemeMotion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**level** | **str** | none turns every effect off; visitors who prefer reduced motion always get none. | [optional] 
**reveal** | [**PagesThemeRequestThemeMotionReveal**](PagesThemeRequestThemeMotionReveal.md) |  | [optional] 
**progress_bar** | **bool** | A thin bar at the top that fills as the visitor scrolls. | [optional] 
**progress** | [**PagesThemeRequestThemeMotionProgress**](PagesThemeRequestThemeMotionProgress.md) |  | [optional] 
**intro** | **str** | A skippable opening: the avatar (logo) or the display name, once per visit. | [optional] 
**intro_skip** | **str** | The skip control: a themed pill button, a plain text link, or none (tapping anywhere or any key still skips). | [optional] 
**intro_skip_label** | **str** |  | [optional] 
**intro_skip_position** | **str** |  | [optional] 
**intro_duration_ms** | **int** | How long the intro shows before fading out. | [optional] 
**intro_repeat** | **str** | session: once per visit; always: on every page load. | [optional] 
**intro_style** | [**PagesThemeRequestThemeMotionIntroStyle**](PagesThemeRequestThemeMotionIntroStyle.md) |  | [optional] 
**cursor** | **str** | Desktop only; the system cursor stays usable. | [optional] 
**cursor_emoji** | **str** |  | [optional] 
**cursor_style** | [**PagesThemeRequestThemeMotionCursorStyle**](PagesThemeRequestThemeMotionCursorStyle.md) |  | [optional] 
**cursor_trail** | **bool** | Fading dots behind the pointer; full level only. | [optional] 
**trail** | [**PagesThemeRequestThemeMotionTrail**](PagesThemeRequestThemeMotionTrail.md) |  | [optional] 
**effects** | **bool** | Global switch for effects (page defaults and every block style.effects); false turns them all off. | [optional] 
**effects_preset** | **str** | A ready-made set of effects for the whole page (avatar, name, buttons, cards…). A block&#39;s own style.effects for a target wins there. | [optional] 
**effects_defaults** | [**PagesThemeRequestThemeMotionEffectsDefaults**](PagesThemeRequestThemeMotionEffectsDefaults.md) |  | [optional] 
**effects_intensity** | **float** | Multiplies every effect&#39;s intensity; 0 turns them off. | [optional] 
**effects_speed** | **float** | Speeds every effect up (2 &#x3D; twice as fast) or down (0.5 &#x3D; half speed). | [optional] 
**color_scheme_toggle** | **bool** | Legacy: same as scheme.toggle.enabled. | [optional] 
**scheme** | [**PagesThemeRequestThemeMotionScheme**](PagesThemeRequestThemeMotionScheme.md) |  | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_motion import PagesThemeRequestThemeMotion

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeMotion from a JSON string
pages_theme_request_theme_motion_instance = PagesThemeRequestThemeMotion.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeMotion.to_json())

# convert the object into a dict
pages_theme_request_theme_motion_dict = pages_theme_request_theme_motion_instance.to_dict()
# create an instance of PagesThemeRequestThemeMotion from a dict
pages_theme_request_theme_motion_from_dict = PagesThemeRequestThemeMotion.from_dict(pages_theme_request_theme_motion_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# PagesApplyRequestSpec


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**username** | **str** | A guard: apply refuses when it is not the page owner’s username. | [optional] 
**profile** | [**PagesPlanRequestProfile**](PagesPlanRequestProfile.md) |  | [optional] 
**theme** | [**PagesPlanRequestTheme**](PagesPlanRequestTheme.md) |  | [optional] 
**seo** | [**PagesPlanRequestSeo**](PagesPlanRequestSeo.md) |  | [optional] 
**hide_branding** | **bool** |  | [optional] 
**site** | **str** | Where the page lives on your own site (Pro); null clears it. See /site. | [optional] 
**link_settings** | [**PagesPlanRequestLinkSettings**](PagesPlanRequestLinkSettings.md) |  | [optional] 
**blocks** | [**List[PagesPlanRequestBlocksInner]**](PagesPlanRequestBlocksInner.md) |  | 

## Example

```python
from linkyhub_api.models.pages_apply_request_spec import PagesApplyRequestSpec

# TODO update the JSON string below
json = "{}"
# create an instance of PagesApplyRequestSpec from a JSON string
pages_apply_request_spec_instance = PagesApplyRequestSpec.from_json(json)
# print the JSON string representation of the object
print(PagesApplyRequestSpec.to_json())

# convert the object into a dict
pages_apply_request_spec_dict = pages_apply_request_spec_instance.to_dict()
# create an instance of PagesApplyRequestSpec from a dict
pages_apply_request_spec_from_dict = PagesApplyRequestSpec.from_dict(pages_apply_request_spec_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



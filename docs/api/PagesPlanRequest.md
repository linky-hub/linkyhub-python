# PagesPlanRequest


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
**prune** | **bool** | Remove blocks that have no key. Default false: they are left alone and listed as unmanaged. | [optional] 
**prune_fields** | **bool** | Clear block settings the live block has but the spec leaves out (default false: omitted settings are kept). null on a setting always clears it. | [optional] 
**allow_empty** | **bool** | Allow new blocks whose required content is empty. | [optional] 
**draft** | **bool** | Compare with (plan) or write to (apply) the page’s draft instead of the live page. | [optional] 

## Example

```python
from linkyhub_api.models.pages_plan_request import PagesPlanRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PagesPlanRequest from a JSON string
pages_plan_request_instance = PagesPlanRequest.from_json(json)
# print the JSON string representation of the object
print(PagesPlanRequest.to_json())

# convert the object into a dict
pages_plan_request_dict = pages_plan_request_instance.to_dict()
# create an instance of PagesPlanRequest from a dict
pages_plan_request_from_dict = PagesPlanRequest.from_dict(pages_plan_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



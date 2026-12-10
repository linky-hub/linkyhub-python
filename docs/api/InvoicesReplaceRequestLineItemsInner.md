# InvoicesReplaceRequestLineItemsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** |  | 
**quantity** | **float** | Halves allowed: 1.5 days. | 
**unit_price_cents** | **int** |  | 

## Example

```python
from linkyhub_api.models.invoices_replace_request_line_items_inner import InvoicesReplaceRequestLineItemsInner

# TODO update the JSON string below
json = "{}"
# create an instance of InvoicesReplaceRequestLineItemsInner from a JSON string
invoices_replace_request_line_items_inner_instance = InvoicesReplaceRequestLineItemsInner.from_json(json)
# print the JSON string representation of the object
print(InvoicesReplaceRequestLineItemsInner.to_json())

# convert the object into a dict
invoices_replace_request_line_items_inner_dict = invoices_replace_request_line_items_inner_instance.to_dict()
# create an instance of InvoicesReplaceRequestLineItemsInner from a dict
invoices_replace_request_line_items_inner_from_dict = InvoicesReplaceRequestLineItemsInner.from_dict(invoices_replace_request_line_items_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



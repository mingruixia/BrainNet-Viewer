function [values,limits,status]=mappedDomain(values,limits)
%MAPPEDDOMAIN Validate Node/Edge display domains before drawing.
if ~isnumeric(values)||~isreal(values)||(~isempty(values)&&~isvector(values))||any(~isfinite(values(:)))
    error('BNV:MappedColor:InvalidValues','Mapped values must be a real finite vector.');
end
if ~isnumeric(limits)||~isreal(limits)||(~isempty(limits)&&(~isvector(limits)||numel(limits)~=2))||any(~isfinite(limits(:)))
    error('BNV:MappedColor:InvalidRange','Mapped limits must be two real finite ordered numbers.');
end
values=double(values(:));limits=double(limits(:).');
if ~isempty(limits)&&limits(1)>limits(2)
    error('BNV:MappedColor:InvalidRange','Mapped color limits are reversed.');
end
status="no_data";
if isempty(values),return;end
if isempty(limits),limits=[min(values) max(values)];end
status="continuous";
if limits(1)==limits(2)
    if any(values~=limits(1))
        error('BNV:MappedColor:ConflictingRange','Equal color limits cannot represent different values.');
    end
    status="constant";
elseif ~isfinite(limits(2)-limits(1))
    error('BNV:MappedColor:InvalidRange','Mapped color range overflowed; rescale values and limits.');
end
end

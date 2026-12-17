import {test,expect} from 'vitest'
import {render,screen} from '@testing-library/react'
import App from '../src/App'
test('shows product name',()=>{render(<App/>);expect(screen.getByText('Nudge')).toBeTruthy()})
